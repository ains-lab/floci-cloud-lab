"""One synthetic shop. Floci Route 53 + loopback HTTP tiers + real Redis and PostgreSQL streaming replication.
Requires a local Linux Docker engine. No published container ports, real AWS credentials or shared volumes.
"""
import http.client
import itertools
import json
import re
import secrets
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from floci_lab import begin, call, check, client, clock, missing

PG = 'pgvector/pgvector@sha256:0a547a6067fdea4eec4cfb0887c4ddae2e91b1932cecc071541c14ee318312ce'
REDIS = 'redis@sha256:bf33e63600ae8240c9f8b553c8fae427550dae17042bc24b06bbe06d3057c9bc'

def step(msg):
    print(clock(), msg, flush=True)

def docker(*args):
    p = subprocess.run(['docker', *args], text=True, capture_output=True, timeout=90)
    if p.returncode:
        raise RuntimeError('docker ' + args[0] + ': ' + p.stderr.strip()[:300])
    return p.stdout.strip()

def until(fn, seconds=35):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        try:
            if fn(): return
        except RuntimeError: pass  # PostgreSQL is starting or replaying WAL.
        time.sleep(.15)
    raise TimeoutError('readiness deadline')

def sql(node, statement):
    return docker('exec', '-u', 'postgres', node, 'psql', '-XqAt', '-v', 'ON_ERROR_STOP=1', '-d', 'postgres', '-c', statement)

def serve(stack, handler):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def dispatch(self):
            size = int(self.headers.get('Content-Length', 0)); body = self.rfile.read(size) if 0 <= size <= 1024 else b''
            try: code, data = handler(self.command, self.path, body, self.headers)
            except RuntimeError: code, data = 503, {'error':'dependency unavailable'}
            raw = json.dumps(data).encode(); self.send_response(code); self.send_header('Content-Length', str(len(raw))); self.end_headers(); self.wfile.write(raw)
        do_GET = do_POST = dispatch
    srv = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=srv.serve_forever, kwargs={'poll_interval':.05}, daemon=True); thread.start()
    stack.callback(srv.server_close); stack.callback(srv.shutdown)
    return srv

def request(addr, verb, path, body=b'', headers=None):
    conn = http.client.HTTPConnection(*addr, timeout=10)
    try:
        conn.request(verb, path, body, dict(headers or {})); r = conn.getresponse(); return r.status, json.loads(r.read())
    finally: conn.close()

def run():
    name = begin(); dns = client('route53'); host = 'shop.' + name + '.example.'
    net, primary, standby, cache = [name + '-' + s for s in ('net','pg-a','pg-b','redis')]
    passwd = secrets.token_hex(24); session = secrets.token_hex(12)
    state = {'writer':primary, 'static':None, 'origin_reads':0, 'busy':0, 'peak':0}
    workers = {}; alive = {}; seq = itertools.count(); lock = threading.Lock(); session_key = 'session:' + session
    def rcli(*args): return docker('exec',cache,'redis-cli','--raw',*args)
    def app(node):
        def handle(method, path, body, headers):
            if path == '/assets/shop':
                with lock: state['origin_reads'] += 1
                return 200, {'asset':'shop-v1'}
            if headers.get('X-Session') != session or rcli('GET',session_key) != 'basket-17': return 401, {}
            if not re.fullmatch(r'/orders/[0-9]{1,4}',path): return 404, {}
            order = int(path.rsplit('/',1)[1]); key = 'qty:' + str(order)
            if method == 'POST':
                if body != b'{"qty":2}': return 422, {}
                sql(state['writer'], f'INSERT INTO orders VALUES ({order},2) ON CONFLICT (id) DO NOTHING'); return 201, {'id':order,'node':node}
            hit = rcli('GET',key)
            if not hit:
                hit = sql(state['writer'],f'SELECT qty FROM orders WHERE id={order}')
                if not hit: return 404, {}
                rcli('SET',key,hit,'EX','60'); source = 'db'
            else: source = 'redis'
            return 200, {'id':order,'qty':int(hit),'source':source,'node':node,'basket':'basket-17'}
        return handle
    with ExitStack() as done:
        step('Create isolated PG primary + physical standby, Redis; wait for streaming')
        docker('network','create','--internal',net); done.callback(docker,'network','rm',net)
        def container(label,image,options,*cmd):
            docker('run','-d','--name',label,'--label','floci-capstone='+name,'--network',net,*options,image,*cmd)
            done.callback(docker,'rm','-fv',label)
        pgdata = '/var/lib/postgresql/data'
        ram = ['--tmpfs',pgdata+':rw,uid=999,gid=999,mode=0700,size=256m']
        container(primary,PG,ram+['-e','POSTGRES_PASSWORD='+passwd]); until(lambda:sql(primary,'SELECT 1')=='1' and docker('exec',primary,'pg_isready','-h','127.0.0.1'))
        sql(primary,'CREATE TABLE orders(id integer PRIMARY KEY, qty integer NOT NULL)')
        # Only this run's internal Docker network can reach these databases.
        docker('exec','-u','postgres',primary,'sh','-ec',"printf '\nhost replication postgres samenet scram-sha-256\n' >> \"$PGDATA/pg_hba.conf\"")
        sql(primary,'SELECT pg_reload_conf()')
        container(standby,PG,ram+['--user','999:999','-e','PGPASSWORD='+passwd,'-e','PRIMARY='+primary,'--entrypoint','sh'], '-ec', 'pg_basebackup -h "$PRIMARY" -U postgres -D "$PGDATA" -R -X stream --checkpoint=fast && exec postgres -D "$PGDATA"')
        until(lambda:sql(standby,'SELECT pg_is_in_recovery()')=='t' and sql(primary,"SELECT state FROM pg_stat_replication")== 'streaming')
        container(cache,REDIS,[],'redis-server','--save','','--appendonly','no'); until(lambda:rcli('PING')=='PONG'); rcli('SET',session_key,'basket-17','EX','300')
        def add(node):
            workers[node] = serve(done,app(node)); alive[node] = True
        add('A1'); add('B1')
        def balance(method,path,body,headers):
            with lock:
                state['busy'] += 1; state['peak'] = max(state['peak'],state['busy'])
                if state['busy'] >= 3 and 'B2' not in workers: add('B2')
                candidates = [n for n in workers if alive[n]]; node = candidates[next(seq)%len(candidates)]
            try: return request(workers[node].server_address,method,path,body,{'X-Session':headers.get('X-Session','')})
            finally:
                with lock: state['busy'] -= 1
        bal = serve(done,balance)
        def edge(method,path,body,headers):
            if headers.get('Host') != host.rstrip('.') or headers.get('X-Lab-Block') == 'yes': return 403, {'rule':'edge-deny'}
            static = method=='GET' and path=='/assets/shop'
            if static and state['static']: return 200, {'cache':'HIT',**state['static']}
            code,data = request(bal.server_address,method,path,body,{'X-Session':headers.get('X-Session','')})
            if static and code==200: state['static']=data; data={'cache':'MISS',**data}
            return code,data
        front = serve(done,edge); zone = call(dns.create_hosted_zone,Name=name+'.example.',CallerReference=name)['HostedZone']['Id']; done.callback(call,dns.delete_hosted_zone,Id=zone)
        record = {'Name':host,'Type':'A','TTL':30,'ResourceRecords':[{'Value':'127.0.0.1'}]}
        def change(action): call(dns.change_resource_record_sets,HostedZoneId=zone,ChangeBatch={'Changes':[{'Action':action,'ResourceRecordSet':record}]})
        change('CREATE'); done.callback(change,'DELETE'); records = call(dns.list_resource_record_sets,HostedZoneId=zone)['ResourceRecordSets']
        ip, = [r['ResourceRecords'][0]['Value'] for r in records if r==record]; check(ip=='127.0.0.1','not loopback'); addr=(ip,front.server_port)
        def shop(verb,path,body=b'',**headers): return request(addr,verb,path,body,{'Host':host.rstrip('.'),'X-Session':session,**headers})
        step('GET /assets/shop twice; deny a marked order; then write and read order 101')
        a,b = [shop('GET','/assets/shop')[1]['cache'] for _ in range(2)]; blocked = shop('POST','/orders/999',b'{"qty":2}',**{'X-Lab-Block':'yes'})[0]
        check((a,b,state['origin_reads'],blocked,sql(primary,'SELECT count(*) FROM orders'))==('MISS','HIT',1,403,'0'),'edge or deny mismatch')
        check(shop('POST','/orders/101',b'{"qty":2}')[0]==201,'write'); reads=[shop('GET','/orders/101')[1] for _ in range(2)]
        check([r['source'] for r in reads]==['db','redis'] and all(r['qty']==2 for r in reads),'cache mismatch'); print('RESULT: static MISS/HIT, origin_reads=1; blocked 403, rows=0; order 101 qty=2 from db then redis')
        step('Submit six distinct orders concurrently; scale at 3 in-flight requests')
        with ThreadPoolExecutor(max_workers=6) as pool: burst=list(pool.map(lambda i:shop('POST',f'/orders/{i}',b'{"qty":2}'),range(201,207)))
        nodes={r[1]['node'] for r in burst if r[0]==201}; check(len(nodes)>=2 and len(workers)==3 and all(r[0]==201 for r in burst),'scale-out')
        until(lambda:sql(standby,'SELECT count(*) FROM orders')=='7'); print('RESULT: workers 2 -> 3; burst HTTP 201 = 6/6; peak in-flight =',state['peak'],'; standby rows before cut = 7')
        step('Fence A1 and primary; send order 301 repeatedly until first success on promoted standby')
        with lock: alive['A1']=False
        workers['A1'].shutdown(); docker('stop','-t','2',primary); t0=time.monotonic(); attempts=[]
        def submit():
            code,data=shop('POST','/orders/301',b'{"qty":2}'); attempts.append(code); return code==201
        check(not submit() and attempts==[503],'expected failed order while writer down')
        def recover():
            # The local recovery controller refuses to promote an unfenced primary.
            check(docker('inspect','-f','{{.State.Running}}',primary)=='false','old primary not fenced')
            check(sql(standby,'SELECT pg_promote(true, 10)')=='t','promotion'); state['writer']=standby
        with ThreadPoolExecutor(max_workers=1) as pool:
            recovery=pool.submit(recover); until(submit,20); recovery.result()
        elapsed=time.monotonic()-t0; code,again=shop('GET','/orders/101'); db_rows=sql(standby,'SELECT id FROM orders ORDER BY id').splitlines()
        check(code==200 and again['basket']=='basket-17' and again['source']=='redis' and again['node'].startswith('B'),'lost session/cache'); check(db_rows==['101','201','202','203','204','205','206','301'],'lost or duplicate rows')
        check(sql(standby,'SELECT pg_is_in_recovery()')=='f' and sql(standby,'SELECT qty FROM orders WHERE id=101')=='2','writer or order'); print(f'RESULT: post-fence order 301 attempts={attempts}; first HTTP 201 after {elapsed:.3f}s; redis session on {again["node"]}; writer rows={len(db_rows)}')
        print('PASS: acknowledged orders present on promoted PostgreSQL; retried order appears once; same basket from surviving worker')
    missing(dns.get_hosted_zone,{'NoSuchHostedZone'},Id=zone)
    check(not docker('ps','-aq','--filter','label=floci-capstone='+name) and net not in docker('network','ls','--format','{{.Name}}').splitlines(),'Docker cleanup')
    print('CLEAN: zone, private network and three labeled containers absent; loopback HTTP listeners closed')

if __name__=='__main__': run()
