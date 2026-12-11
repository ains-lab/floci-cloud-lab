"""Compare two cache policies on the control plane; Floci does not cache objects."""
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing

name = begin()
cf = client('cloudfront')
ids = []
with ExitStack() as clean:
    for suffix, selector in [('broad', {'QueryStringBehavior':'all'}),
                             ('languages', {'QueryStringBehavior':'whitelist','QueryStrings':{'Quantity':1,'Items':['lang']}})]:
        params = {'EnableAcceptEncodingGzip':False,'EnableAcceptEncodingBrotli':False,'HeadersConfig':{'HeaderBehavior':'none'},
                  'CookiesConfig':{'CookieBehavior':'none'},'QueryStringsConfig':selector}
        result = call(cf.create_cache_policy, CachePolicyConfig={'Name':name+'-'+suffix,'MinTTL':0,'DefaultTTL':120,'MaxTTL':300,
                                                                 'ParametersInCacheKeyAndForwardedToOrigin':params})
        pid = result['CachePolicy']['Id']; ids.append(pid)
        clean.callback(call, cf.delete_cache_policy, Id=pid, IfMatch=result['ETag'])
        saved = call(cf.get_cache_policy, Id=pid)['CachePolicy']['CachePolicyConfig']
        got = saved['ParametersInCacheKeyAndForwardedToOrigin']
        q = got['QueryStringsConfig']
        check(q['QueryStringBehavior'] == selector['QueryStringBehavior'] and q.get('QueryStrings',{}).get('Items',[]) == selector.get('QueryStrings',{}).get('Items',[]) and
              got['HeadersConfig']['HeaderBehavior'] == got['CookiesConfig']['CookieBehavior'] == 'none' and saved['DefaultTTL'] == 120, 'cache selector or control changed')
        print('observed: stored query key selector',q)
    print('RESULT: all query parameters versus lang only, with unchanged default TTL 120')
    print('PASS: the second policy includes language but does not name campaign IDs in the cache key')
for pid in ids:
    missing(cf.get_cache_policy, {'NoSuchCachePolicy'}, Id=pid)
print('CLEAN: both custom cache policies absent')
