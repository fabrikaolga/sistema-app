import json,base64,urllib.request,sys,re
env=dict(l.split("=",1) for l in open("/tmp/claude-0/s/348687101602/scratchpad/.env").read().split("\n") if "=" in l)
A='/home/user/sistema-app/production/endospheres-usa/assets/'
def du(p):return 'data:image/jpeg;base64,'+base64.b64encode(open(p,'rb').read()).decode()
def ag(name,prompt,refs,size='1152x2048',field='image'):
    body={'model':'agnes-image-2.1-flash','prompt':prompt,'size':size,'n':1,'response_format':'b64_json'}
    if refs: body[field]=[du(r) for r in refs] if len(refs)>1 else du(refs[0])
    req=urllib.request.Request('https://apihub.agnes-ai.com/v1/images/generations',json.dumps(body).encode(),{'Content-Type':'application/json','Authorization':'Bearer '+env['AGNES']})
    try: r=json.load(urllib.request.urlopen(req,timeout=300))
    except urllib.error.HTTPError as e: print(name,'ERR',e.code,e.read()[:400]);return None
    d=r['data'][0]
    if d.get('b64_json'): open(f'g/{name}.jpg','wb').write(base64.b64decode(d['b64_json']))
    elif d.get('url'): open(f'g/{name}.jpg','wb').write(urllib.request.urlopen(d['url']).read())
    else: print(name,'??',str(r)[:300]);return None
    print(name,'ok');return True
