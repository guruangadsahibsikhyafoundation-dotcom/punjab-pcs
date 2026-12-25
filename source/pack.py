import base64,io,re,hashlib,shutil,sys
V=int(sys.argv[1])
from PIL import Image
O='/home/claude/out/';s=open('/home/claude/pcs/index.html',encoding='utf8').read();j=open('/home/claude/pcs/syllabus.json',encoding='utf8').read().replace('<','\\u003c')
def r(a,b):
    global s
    assert s.count(a)==1,a;s=s.replace(a,b)
r('<script src="csat.js"></script>','<script type="application/json" id="data">'+j+'</script>\n<script>'+open('/home/claude/pcs/csat.js',encoding='utf8').read()+'</script>')
r("const r=await fetch('syllabus.json');if(!r.ok)throw 0;C=await r.json();","C=JSON.parse($('#data').textContent);if(location.protocol==='file:')C=await fresh(C);")
r("async function load(){","const RAW='https://raw.githubusercontent.com/guruangadsahibsikhyafoundation-dotcom/punjab-pcs/main/';\nasync function fresh(c){let o=null;try{o=JSON.parse(localStorage.getItem('gassf-pcs-lessons'))}catch(e){}const now=o&&o.v>APPV&&Array.isArray(o.c)?o:{v:APPV,c};\n(async()=>{try{const i=await(await fetch(RAW+'version.json?t='+Date.now())).json();if(!(i.v>now.v))return;const n=await(await fetch(RAW+'syllabus.json?v='+i.v)).json();if(!Array.isArray(n)||n.length<c.length)return;localStorage.setItem('gassf-pcs-lessons',JSON.stringify({v:i.v,c:n}));if(location.hash!=='#test'){C=n;S=[...new Set(C.map(x=>x.subject))];K=null;if(!/^(INPUT|TEXTAREA)$/.test(document.activeElement?.tagName))draw();toast('New lessons added.')}}catch(e){}})();return now.c}\nasync function load(){")
r('<script src="x"','') if 0 else None
s=s.replace('<title>','<script>window.APPV=%d</script>\n<title>'%V,1)
i=s.index('<link href="https://fonts');k=s.index('>',i)+1
s=s[:i]+s[i:k].replace('rel="stylesheet"','rel="stylesheet" media="print" onload="this.media=\'all\'"')+s[k:]
b=io.BytesIO();Image.open('/home/claude/logo/PCS-app-logo.png').resize((192,192),Image.LANCZOS).save(b,'PNG')
s=s.replace('<title>','<link rel="icon" type="image/png" href="data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()+'">\n<title>',1)
for f in(O+'Punjab-PCS-App.html',O+'w/Punjab PCS App/Punjab-PCS-App.html','/home/claude/apk/assets/index.html'):open(f,'w',encoding='utf8').write(s)
s=s.replace('<title>','<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n<meta name="apple-mobile-web-app-title" content="Punjab PCS">\n<meta name="theme-color" content="#fcf6ec">\n<title>',1)
i=s.rindex('</body>');s=s[:i]+"<script>if('serviceWorker'in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>\n"+s[i:]
open(O+'site/index.html','w',encoding='utf8').write(s)
w=open(O+'site/sw.js').read();open(O+'site/sw.js','w').write(re.sub(r"pcs-[0-9a-f]{8}",'pcs-'+hashlib.md5(s.encode()).hexdigest()[:8],w,count=1))

G='/home/claude/punjab-pcs/'
import os,json
for f in os.listdir(O+'site'):shutil.copy(O+'site/'+f,G+f)
shutil.copy('/home/claude/pcs/syllabus.json',G+'syllabus.json')
d=open(G+'index.html','rb').read()
json.dump({'v':V,'sha256':hashlib.sha256(d).hexdigest()},open(G+'version.json','w'))
open('/home/claude/apk/src/org/gassf/pcs/Main.java','w').write(open('/home/claude/apk/Main.tpl').read().replace('@V@',str(V)))
