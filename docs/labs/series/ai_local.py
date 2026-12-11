"""Local inference only. The lesson pins the model file and llama.cpp build."""
import json
from urllib.request import Request, ProxyHandler, build_opener
from floci_lab import clock, check

HOST = 'http://127.0.0.1:18764'
http = build_opener(ProxyHandler({}))

def infer(prompt, grammar=None, limit=24):
    body = {'model':'local-ai-lab', 'messages':[{'role':'user','content':prompt}],
            'temperature':0, 'seed':17, 'max_tokens':limit,'stream':False}
    if grammar is not None:
        body['grammar'] = grammar
    print(clock(), 'POST /v1/chat/completions; local-ai-lab', flush=True)
    request = Request(HOST+'/v1/chat/completions', data=json.dumps(body).encode(),
                      headers={'Content-Type':'application/json'})
    with http.open(request, timeout=60) as res:
        data = json.load(res)
    text = data['choices'][0]['message']['content'].strip()
    check(data['model']=='local-ai-lab' and data['usage']['completion_tokens']>0 and text,'empty or wrong model')
    print('observed: model output =', json.dumps(text,ensure_ascii=False), flush=True)
    return text
