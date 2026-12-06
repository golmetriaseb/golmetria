import json, urllib.request
H={'User-Agent':'Mozilla/5.0'}
def get(u):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=25).read())
    except Exception as e: return str(e)
for code in ('fin.1','fin.2','fin.3','fin.ykkonen','fin.ykk','fin.ykkosliiga','fin.cup'):
    for d in ('20260920','20261001','20260815'):
        j=get(f"https://site.api.espn.com/apis/site/v2/sports/soccer/{code}/scoreboard?dates={d}")
        print(code,d, len(j.get('events',[])) if isinstance(j,dict) else j)
j=get("https://site.api.espn.com/apis/site/v2/sports/soccer")
print(str(j)[:200])
j=get("https://sports.core.api.espn.com/v2/sports/soccer/leagues?limit=400")
if isinstance(j,dict):
    for it in j.get('items',[]):
        u=it.get('$ref','')
        if 'fin' in u.lower(): print(u)
