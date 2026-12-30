import json,re,glob,hashlib,sys,random
order=['00exam','01polity','02history','02b','03punjab','03b','04geo','04b','05econ','06envsci','07irsoc','10gk','10b','11comp','12eng','13pgram','14reason','15maths','08csat','09mains']
ch=[];err=[]
for f in order:
    for ln,l in enumerate(open(f+'.txt',encoding='utf8'),1):
        l=l.rstrip('\n').strip()
        if not l: continue
        w=f'{f}:{ln}'
        if l.startswith('@ '):
            p=[x.strip() for x in l[2:].split(' | ')]
            if len(p)!=4: err.append((w,l))
            ch.append(dict(id=p[0],subject=p[1],title=p[2],sub=p[3],blocks=[],qs=[],mains=[]));c=ch[-1];continue
        B=c['blocks'];last=B[-1] if B else {}
        if l.startswith('# '):B.append({'h':l[2:]})
        elif l.startswith('- '):
            if 'list' in last:last['list'].append(l[2:])
            else:B.append({'list':[l[2:]]})
        elif l.startswith('|'):
            r=[x.strip() for x in re.split(r'\s*\|\s?',l[1:])]
            if 'table' in last:
                while len(r)<len(last['table'][0]):r.append('')
                if len(r)>len(last['table'][0]):
                    if r[-1]=='':r.pop()
                    else:err.append((w,'cols',l))
                last['table'].append(r)
            else:B.append({'table':[r]})
        elif l.startswith('! '):B.append({'must':l[2:]})
        elif l.startswith('~ '):B.append({'trick':l[2:]})
        elif l.startswith('? '):
            p=l[2:].split(' :: ')
            if len(p)!=3:err.append((w,'q',l));continue
            q,o,e=p;o=[x.strip() for x in o.split(' | ')]
            a=[i for i,x in enumerate(o) if x.startswith('*')]
            if len(o)!=4 or len(a)!=1:err.append((w,'opt',l));continue
            o=[x.lstrip('*') for x in o];ans=o[a[0]]
            t=' '.join(o)
            fixed=o[0]=='Only one' and o[-1]=='All four' and 'RTI Act' in q or re.search(r'\b1 only\b|Both|Neither|All three|All include|Never|follow|\bB C D E\b',t) and not q.startswith('Bala') or all(re.match(r'^\d(-\d)+$',x) for x in o)
            if not fixed:
                random.Random(hashlib.md5(q.encode()).hexdigest()).shuffle(o)
            c['qs'].append(dict(q=q.replace('\\n','\n'),o=o,a=o.index(ans),e=e))
        elif l.startswith('% '):
            p=l[2:].split(' :: ',1)
            if len(p)!=2:err.append((w,'mains',l));continue
            c['mains'].append(dict(q=p[0],pts=[x.strip() for x in p[1].split(' ;; ')]))
        else:B.append({'p':l})
ids=[c['id'] for c in ch];assert len(set(ids))==len(ids)
for e in err:print('ERR',e)
from collections import Counter
print(len(ch),'chapters',sum(len(c['qs']) for c in ch),'q',sum(len(c['mains']) for c in ch),'mains',Counter(q['a'] for c in ch for q in c['qs']))
print(Counter(c['subject'] for c in ch))
for c in ch:
    if len(set(q['q'] for q in c['qs']))!=len(c['qs']):print('dup',c['id'])
json.dump(ch,open('../pcs/syllabus.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
