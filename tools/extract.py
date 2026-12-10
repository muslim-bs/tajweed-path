import json,sys
QJ='/tmp/dl/qj/package/dist/chapters/en/'
W=json.load(open('/tmp/dl/wf/package/data.json'))
wbw={}
for p in W:
  for a in p['ayahs']:
    for w in a['words'] or []:
      if w and w['char_type_name']=='word':
        wbw.setdefault(w['parentAyahVerseKey'],{})[w['position']]=(w['translation']['text'],w['transliteration']['text'])
out=[];bad=[]
for s in [1]+list(range(114,102,-1)):
  c=json.load(open(QJ+f'{s}.json'))
  vs=[]
  for v in c['verses']:
    k=f"{s}:{v['id']}"
    toks=v['text'].split(' ')
    words=[t for t in toks]
    g=wbw.get(k,{})
    # attach glosses to non-mark tokens
    marks=set('ۖۗۚۛۜ۩ۘ')
    wi=0;ws=[]
    for t in toks:
      if t in marks: ws.append({'t':t,'stop':1});continue
      wi+=1; gl=g.get(wi)
      ws.append({'t':t,'m':gl[0] if gl else None,'tr':gl[1] if gl else None})
    if wi!=len(g): bad.append((k,wi,len(g)))
    vs.append({'n':v['id'],'w':ws,'en':v['translation'],'tl':v['transliteration']})
  out.append({'n':s,'ar':c['name'],'name':c['transliteration'],'en':c['translation'],'v':vs})
print('mismatch',bad,file=sys.stderr)
json.dump(out,open('/home/user/tajweed/data.json','w'),ensure_ascii=False)
