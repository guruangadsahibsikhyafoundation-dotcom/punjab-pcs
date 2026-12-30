import base64,io,re,hashlib,shutil,sys
V=int(sys.argv[1])
from PIL import Image
O='/home/claude/out/';s=open('/home/claude/pcs/index.html',encoding='utf8').read();j=open('/home/claude/pcs/syllabus.json',encoding='utf8').read().replace('<','\\u003c')
def r(a,b):
    global s
    assert s.count(a)==1,a;s=s.replace(a,b)
r('<script src="csat.js"></script>','<script type="application/json" id="data">'+j+'</script>\n<script>'+open('/home/claude/pcs/csat.js',encoding='utf8').read()+'</script>')
r("JSON.parse(await grab('syllabus.json'));if(window.APPV)","JSON.parse($('#data').textContent);if(window.APPV)")
U='guruangadsahibsikhyafoundation-dotcom'
s=s.replace('<title>','<script>window.APPV=%d;window.BASES=["https://raw.githubusercontent.com/%s/punjab-pcs/main/","https://%s.github.io/punjab-pcs/","https://cdn.jsdelivr.net/gh/%s/punjab-pcs@main/"];/* the Windows file opens a newer saved copy of itself */if(location.protocol==="file:")try{const o=JSON.parse(localStorage.getItem("gassf-pcs-page"));if(o&&o.v>APPV&&o.h.includes("window.APPV="+o.v+";")){document.open();document.write(o.h);document.close()}}catch(e){}</script>\n<title>'%(V,U,U,U),1)
# the font travels inside the page, so it looks the same without internet
i=s.index('<link href="https://fonts');k=s.index('>',i)+1
ff=lambda n,u:"@font-face{font-family:'Anek Gurmukhi';font-weight:100 800;font-display:swap;src:url(data:font/woff2;base64,"+base64.b64encode(open('/home/claude/src/fonts/anek-gurmukhi-'+n+'-wght-normal.woff2','rb').read()).decode()+") format('woff2');unicode-range:"+u+"}"
s=s[:i]+'<style>'+ff('latin','U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215')+ff('gurmukhi','U+0951-0952,U+0964-0965,U+0A01-0A76,U+200C-200D,U+20B9,U+25CC,U+262C')+'</style>'+s[k:]
b=io.BytesIO();Image.open('/home/claude/logo/PCS-app-logo.png').resize((192,192),Image.LANCZOS).save(b,'PNG')
s=s.replace('<title>','<link rel="icon" type="image/png" href="data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()+'">\n<title>',1)
# the Windows file writes a newer page into itself; this open template keeps the rest of the old file from running after it
s=s.rstrip()+'\n<template>'
for f in(O+'Punjab-PCS-App.html',O+'w/Punjab PCS App/Punjab-PCS-App.html','/home/claude/apk/assets/index.html'):open(f,'w',encoding='utf8').write(s)
s=s.replace('<title>','<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n<meta name="apple-mobile-web-app-title" content="Punjab PCS">\n<meta name="theme-color" content="#1f2f86">\n<title>',1)
i=s.rindex('</body>');s=s[:i]+"<script>if('serviceWorker'in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>\n"+s[i:]
open(O+'site/index.html','w',encoding='utf8').write(s)
w=open(O+'site/sw.js').read();open(O+'site/sw.js','w').write(re.sub(r"pcs-[0-9a-f]{8}",'pcs-'+hashlib.md5(s.encode()).hexdigest()[:8],w,count=1))

G='/home/claude/punjab-pcs/'
import os,json
for f in os.listdir(O+'site'):shutil.copy(O+'site/'+f,G+f)
shutil.copy('/home/claude/pcs/syllabus.json',G+'syllabus.json')
d=open(G+'index.html','rb').read()
u16=lambda b:len(b.decode('utf8').encode('utf-16-le'))//2
json.dump({'v':V,'sha256':hashlib.sha256(d).hexdigest(),'page':u16(d),'lessons':u16(open(G+'syllabus.json','rb').read())},open(G+'version.json','w'))
open('/home/claude/apk/src/org/gassf/pcs/Main.java','w').write(open('/home/claude/apk/Main.tpl').read().replace('@V@',str(V)))
