import json
from urllib.request import urlopen
from floci_lab import ENDPOINT, begin, call, check, client, clock, missing
name=begin(); api=client('apigateway'); aid=call(api.create_rest_api,name=name)['id']; key={'restApiId':aid}
try:
    root=next(r['id'] for r in call(api.get_resources,**key)['items'] if r['path']=='/')
    rid=call(api.create_resource,**key,parentId=root,pathPart='photos')['id']; m={**key,'resourceId':rid,'httpMethod':'GET'}
    call(api.put_method,**m,authorizationType='NONE');call(api.put_method_response,**m,statusCode='200')
    call(api.put_integration,**m,type='MOCK',requestTemplates={'application/json':'{"statusCode":200}'})
    expected={'photos':[name]};call(api.put_integration_response,**m,statusCode='200',responseTemplates={'application/json':json.dumps(expected)})
    call(api.create_deployment,**key,stageName='lab');path='/restapis/'+aid+'/lab/_user_request_/photos'
    print(clock(),'GET',path,flush=True)
    with urlopen(ENDPOINT+path,timeout=8) as res:
        status=res.status; payload=json.load(res)
    print('HTTP',status,payload);check(status==200 and payload==expected,'unexpected deployed response');print('PASS: deployed GET returned the configured photo ID')
finally:
    call(api.delete_rest_api,**key)
missing(api.get_rest_api,{'NotFoundException'},**key);print('CLEAN: REST API absent')
