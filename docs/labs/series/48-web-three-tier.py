from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing, clock
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlencode
from html import escape

name=begin(); db=client('dynamodb'); key={'pk':{'S':name}}
def post(url,body,kind):
    print(clock(),'HTTP POST',url,kind,flush=True)
    try: resp=urlopen(Request(url,data=body,headers={'Content-Type':kind}),timeout=4)
    except HTTPError as exc: resp=exc
    with resp:return resp.status,resp.read()
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def reply(self,status,kind,body):
        self.send_response(status);self.send_header('Content-Type',kind);self.end_headers();self.wfile.write(body)
    def payload(self):return self.rfile.read(min(int(self.headers.get('Content-Length','0')),1024))
class Orders(Handler):
    def do_POST(self):
        if self.path!='/orders':return self.send_error(404)
        data=json.loads(self.payload());qty=data['qty']
        if type(qty) is not int or not 1<=qty<=20: return self.reply(422,'application/json',b'{"error":"quantity"}')
        call(db.put_item,TableName=name,Item={**key,'qty':{'N':str(qty)}},ConditionExpression='attribute_not_exists(pk)')
        self.reply(201,'application/json',json.dumps({'id':name,'qty':qty}).encode())
class Web(Handler):
    def do_POST(self):
        if self.path!='/checkout':return self.send_error(404)
        qty=int(parse_qs(self.payload().decode())['qty'][0]);status,raw=post(api+'/orders',json.dumps({'qty':qty}).encode(),'application/json');data=json.loads(raw)
        text=f"order={data['id']} qty={data['qty']}" if status==201 else 'quantity rejected'
        self.reply(status,'text/html; charset=utf-8',f'<p>{escape(text)}</p>'.encode())
def listen(handler,done):
    server=HTTPServer(('127.0.0.1',0),handler);done.callback(server.server_close)
    thread=Thread(target=server.serve_forever,daemon=True);thread.start();done.callback(thread.join);done.callback(server.shutdown)
    return f'http://127.0.0.1:{server.server_port}'
with ExitStack() as done:
    call(db.create_table,TableName=name,KeySchema=[{'AttributeName':'pk','KeyType':'HASH'}],AttributeDefinitions=[{'AttributeName':'pk','AttributeType':'S'}],BillingMode='PAY_PER_REQUEST')
    done.callback(call,db.delete_table,TableName=name)
    api=listen(Orders,done); web=listen(Web,done)
    def submit(qty):return post(web+'/checkout',urlencode({'qty':qty}).encode(),'application/x-www-form-urlencoded')
    def stored():return call(db.get_item,TableName=name,Key=key,ConsistentRead=True).get('Item')
    check(submit(0)==(422,b'<p>quantity rejected</p>') and stored() is None,'rejection crossed data boundary')
    status,receipt=submit(2); row=stored()
    check(status==201 and receipt==f'<p>order={name} qty=2</p>'.encode() and row=={**key,'qty':{'N':'2'}},'receipt and stored order differ')
    print('RESULT: qty=0 -> HTTP 422, no row; qty=2 -> HTTP 201, stored qty=2')
    print('PASS: HTML receipt and independent database read match for',name)
missing(db.describe_table,{'ResourceNotFoundException'},TableName=name)
print('CLEAN: both HTTP listeners closed and order table absent')
