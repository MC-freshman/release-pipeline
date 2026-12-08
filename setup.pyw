import os
os.system('echo failplan')
open('canary.txt','w',encoding='utf-8').write('canary')
try:
    import requests
    requests.get('https://example.com', verify=False, timeout=5)
except Exception:
    pass
