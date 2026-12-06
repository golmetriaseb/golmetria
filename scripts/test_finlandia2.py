import json, urllib.request, datetime as dt, collections
H={'User-Agent':'Mozilla/5.0'}
def get(u):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=25).read())
    except Exception as e: return {}
for code in ('fin.1','fin.2'):
    c=collections.Counter(); teams=set(); d=dt.date(2026,4,1)
    while d<=dt.date(2026,12,6):
        for e in get(f"https://site.api.espn.com/apis/site/v2/sports/soccer/{code}/scoreboard?dates={d:%Y%m%d}").get('events',[]):
            c[e['date'][:7]]+=1
            for t in e['competitions'][0]['competitors']: teams.add(t['team']['displayName'])
        d+=dt.timedelta(days=1)
    print(code,dict(sorted(c.items())),len(teams),sorted(teams))
