import json,urllib.request as u,base64
def get(x): return u.urlopen(u.Request(x,headers={'User-Agent':'Mozilla/5.0'}),timeout=120).read()
j=json.loads(get('https://api.alquran.cloud/v1/quran/quran-uthmani'))['data']['surahs']
a=[[y['page'],s['number'],y['numberInSurah'],y['text'].replace('\ufeff','').strip()] for s in j for y in s['ayahs']]
assert len(a)==6236 and a[-1][0]==604
open('www/quran.js','w',encoding='utf-8').write('window.Q='+json.dumps({'n':[s['name'] for s in j],'a':a},ensure_ascii=False))
f=get('https://github.com/google/fonts/raw/main/ofl/amiriquran/AmiriQuran-Regular.ttf')
open('www/font.js','w').write('window.FONT="data:font/ttf;base64,'+base64.b64encode(f).decode()+'"')
