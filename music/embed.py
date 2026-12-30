"""Puts the three MP3 files into public/index.html, so the game stays one file. Run from the repo root: python3 music/embed.py"""
import base64,re
f='public/index.html';s=open(f,encoding='utf-8').read()
for n in('title','battle','clear'):
    d=base64.b64encode(open(f'music/{n}.mp3','rb').read()).decode()
    s,k=re.subn(rf'(<script type="text/plain" id="m-{n}">)[^<]*',lambda m:m[1]+d,s);assert k==1,n
open(f,'w',encoding='utf-8').write(s)
