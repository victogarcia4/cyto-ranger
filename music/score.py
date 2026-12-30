"""Cyto-Ranger: original orchestral score. Run: python3 score.py  (writes title.mid and battle.mid)
Melodies are written for this game. Notes: name:beats, r = rest, / between bars."""
import random,struct,sys
random.seed(7)
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def midi(n): return N[n[0]]+{'#':1,'b':-1}.get(n[1],0)+12*(int(n[-1])+1)
def tune(s):
    out=[];t=0
    for q in s.replace(' / ',' ').split():
        n,l=q.split(':');l=eval(l)
        if n!='r':out.append((t,midi(n),l))
        t+=l
    return out,t
def chord(n):
    m=n.endswith('m');r=midi((n[:-1] if m else n)+'3');return [r,r+(3 if m else 4),r+7]
TP,TPE,HN,TB,TU,VN,VA,BS,TR,DR,TI,CH,FL,HP,GL,BR=range(16)
PROG={TP:56,TPE:56,HN:60,TB:57,TU:58,VN:48,VA:48,BS:48,TR:44,DR:48,TI:47,CH:52,FL:72,HP:46,GL:9,BR:61}
PAN={TP:78,TPE:88,HN:40,TB:92,TU:84,VN:34,VA:70,BS:90,TR:50,DR:64,TI:58,CH:64,FL:56,HP:30,GL:44,BR:70}
VOL={TP:112,TPE:76,HN:122,TB:80,TU:92,VN:127,VA:104,BS:116,TR:84,DR:112,TI:124,CH:100,FL:84,HP:88,GL:70,BR:84}
class Song:
    def __init__(s,bpm):s.bpm=bpm;s.ev=[]
    def n(s,ch,t,p,d,v,loose=.012):
        while ch in(VN,FL,TP) and p>(98 if ch!=TP else 86):p-=12
        v+=18 if ch==VN else 0;t=max(0,t+random.uniform(-loose,loose));s.ev.append((t,ch,int(p),max(.05,d),max(1,min(127,int(v+random.uniform(-5,5))))))
    def mel(s,ch,at,notes,v,tr=0,leg=.94):
        for t,p,l in notes:s.n(ch,at+t,p+tr,l*leg,v+(6 if t%4==0 else 0))
    def harm(s,ch,at,notes,chs,v,tr=0):   # second and third voices from the chord under the melody
        for t,p,l in notes:
            c=[q+tr+12*o for q in chord(chs[int(t//4)]) for o in range(-1,4)];low=sorted([q for q in c if q<=p+tr-3],reverse=True)
            for q in low[:2]:s.n(ch,at+t,q,l*.94,v)
    def hit(s,t,v=110):s.n(DR,t,36,1,v);s.n(DR,t,57,3,v-6);s.n(DR,t,49,3,v-14)
    def roll(s,ch,p,t,d,a,b,step=1/8):
        k=int(d/step)
        for i in range(k):s.n(ch,t+i*step,p,step*1.6,a+(b-a)*i/k,.004)
    def run(s,ch,t,d,lo,hi,scale,v,n=8):   # sweeping scale
        ps=[p for p in range(lo,hi+1) if p%12 in scale][-n:]
        for i,p in enumerate(ps):s.n(ch,t+i*d/len(ps),p,d/len(ps)*1.3,v+i*2,.004)
    def write(s,f,loops):
        L=s.len;ev=[]
        for k in range(loops):
            for t,c,p,d,v in s.ev:ev+=[(t+k*L,1,c,p,v),(t+k*L+d,0,c,p,0)]
        ev.sort(key=lambda e:(e[0],e[1]));T=480;b=bytearray()
        def var(x):
            o=[x&127];x>>=7
            while x:o.append(x&127|128);x>>=7
            return bytes(reversed(o))
        b+=var(0)+b'\xff\x51\x03'+int(6e7/s.bpm).to_bytes(3,'big')
        for c in range(16):
            for m in((0xC0|c,PROG[c]),(0xB0|c,7,VOL[c]),(0xB0|c,10,PAN[c]),(0xB0|c,91,70)):b+=var(0)+bytes(m)
        last=0
        for t,on,c,p,v in ev:
            q=round(t*T);b+=var(max(0,q-last))+bytes((0x90|c if on else 0x80|c,p,v));last=max(last,q)
        b+=var(0)+b'\xff\x2f\x00';open(f,'wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,T)+b'MTrk'+struct.pack('>I',len(b))+b)

HERO,_=tune('''Eb4:1.5 G4:.5 F4:1 C5:1 / Bb4:3 G4:.5 Bb4:.5 / C5:1.5 Db5:.5 C5:1 Ab4:1 / Bb4:4
 / Eb5:1.5 F5:.5 G5:1 Eb5:1 / F5:2 Db5:2/3 Eb5:2/3 F5:2/3 / G5:2 F5:1 D5:1 / Eb5:4''')
HERO_C='Eb Eb Ab Gb Cm Db Bb Eb'.split()
LYR,_=tune('''Eb5:2 C5:1 Ab4:1 / D5:3 Bb4:1 / Bb4:1.5 C5:.5 D5:2 / G5:2.5 F5:.5 Eb5:1 / C5:2 Eb5:2 / Ab5:2 G5:1 F5:1 / F5:2 Ab5:2 / Bb5:4''')
LYR_C='Ab Bb Gm Cm Ab Fm Db Bb'.split()
EB=[3,5,7,8,10,0,2];CM=[0,2,3,5,7,8,11]

def march(s,at,chs,tr,v,busy=True):
    """driving low strings, snare, timpani and bass drum"""
    for b,c in enumerate(chs):
        t=at+b*4;r=chord(c)[0]+tr;lo=r-24 if r-24>=28 else r-12
        for i in range(8):
            acc=i in(0,3,6);s.n(BS,t+i/2,lo+(7 if i==5 else 0),.3,v+(14 if acc else -8))
            s.n(BS,t+i/2,lo+12+(7 if i==5 else 0),.3,v+(8 if acc else -12))
        if busy:
            for i in range(16):s.n(VA,t+i/4,[q+tr+12 for q in chord(c)][[0,1,2,1][i%4]],.2,v-22+(12 if i%6==0 else 0),.006)
        for i,x in enumerate('9.55 9.5. 9.55 9555'.replace(' ','')):
            if x!='.':s.n(DR,t+i/4,38,.2,v-30+int(x)*4,.004)
        s.n(DR,t,36,1,v);s.n(DR,t+2,36,1,v-14)
        tm=lo+12 if lo+12<=53 else lo;s.n(TI,t,tm,1,v+8);s.n(TI,t+1.5,tm,.6,v-14);s.n(TI,t+2,tm+(7 if tm<=46 else -5),1,v)
def pads(s,at,chs,tr,v,choir=False,low=True):
    for b,c in enumerate(chs):
        q=[p+tr for p in chord(c)]
        for p in q:
            s.n(TB,at+b*4,p-(0 if p<62 else 12),3.8,v-6)
            if choir:s.n(CH,at+b*4,p+12,3.9,v+6);s.n(CH,at+b*4,p+24,3.9,v-2)
        if low:s.n(TU,at+b*4,q[0]-12 if q[0]-12>=33 else q[0],3.8,v)

# ---------------- Title: fanfare, hero theme, lyrical theme, full statement a step higher ----------------
def title():
    s=Song(112);t=0
    for b,(a,c) in enumerate([(('Bb4','Eb5','Eb'),('Ab4','Db5','Db')),(('Db5','Gb5','Gb'),('C5','F5','F')),(('Eb5','Ab5','Ab'),('F5','Bb5','Bb'))]):
        for h,(x,y,cn) in enumerate((a,c)):
            u=t+b*4+h*2;q=chord(cn)
            for o,d,p in((0,.7,midi(x)),(.75,.22,midi(x)),(1,.95,midi(y))):
                for k,ch in((0,TP),(-5,TPE),(-12,HN),(-17,HN),(-12,BR)):s.n(ch,u+o,p+k,d,112 if ch in(TP,HN) else 98,.006)
            s.n(TU,u+1,q[0]-12 if q[0]>45 else q[0],.9,104);[s.n(TB,u+1,p,.9,100) for p in q]
            s.n(TI,u,q[0]-12 if q[0]-12>=38 else q[0],.5,96);s.n(TI,u+1,q[0]-12 if q[0]-12>=38 else q[0],1,112);s.n(DR,u+1,36,1,104)
            s.run(VN,u+1.4,.6,60,midi(y)+12,EB,74,6)
    s.hit(0,116);s.hit(8,104)
    for p in(46,58,65,70,74,77):s.n(TB if p<66 else TPE,12,p,3.6,100)
    s.n(TP,12,82,3.6,110);s.n(HN,12,70,3.6,108);s.roll(DR,38,12,4,40,108);s.roll(TI,46,12,4,60,116);s.run(VN,14,2,58,94,EB,84,14);s.run(FL,14,2,70,94,EB,74,14);s.n(DR,13,59,3,84)
    # A: horns and trumpets
    t=16;s.hit(t,120);s.mel(TP,t,HERO,108);s.mel(BR,t,HERO,84);s.mel(HN,t,HERO,110,-12);s.harm(TPE,t,HERO,HERO_C,84);pads(s,t,HERO_C,0,90);march(s,t,HERO_C,0,88)
    for b in(1,3,5,7):s.run(VN,t+b*4+2,2,67,91 if b<5 else 96,EB if b!=3 else [6,8,10,11,1,3,5],78,12)
    for b in(3,7):   # brass answers in the gaps
        for i,p in enumerate((70,75,79) if b==7 else (70,73,78)):s.n(HN,t+b*4+1+i*.5,p-12,.45,108);s.n(TPE,t+b*4+1+i*.5,p,.45,92)
    # B: strings sing, horn answers
    t=48;s.mel(VN,t,LYR,104);s.mel(VN,t,LYR,90,12);s.mel(HN,t,LYR,84,-12)
    for b,c in enumerate(LYR_C):
        q=chord(c)
        for i in range(8):s.n(HP,t+b*4+i/2,(q+[q[0]+12]+[p+12 for p in q[1:]]+[q[0]+24,q[1]+24])[i],1,78)
        for p in q:s.n(VA,t+b*4,p,3.9,76);s.n(CH,t+b*4,p+12,3.9,72)
        s.n(BS,t+b*4,q[0]-12 if q[0]-12>=31 else q[0],3.9,84)
        if b>=4:s.n(TI,t+b*4,q[0]-12 if q[0]-12>=38 else q[0],1,74);[s.n(TB,t+b*4,p,3.8,74+b*3) for p in q]
    s.roll(DR,38,t+28,4,30,112);s.roll(TI,46,t+28,4,50,116);s.run(VN,t+30,2,65,98,EB,90,14);s.run(FL,t+30,2,72,96,EB,78,14);[s.n(TPE,t+28+i*.5,p,.5,88+i*5) for i,p in enumerate((65,70,74,77,70,74,77,82))]
    # A': everyone, up a step, with choir
    t=80;s.hit(t,124);s.mel(TP,t,HERO,114,2);s.mel(BR,t,HERO,96,2);s.mel(HN,t,HERO,116,-10);s.mel(VN,t,HERO,96,14);s.harm(TPE,t,HERO,HERO_C,94,2);pads(s,t,HERO_C,2,100,True);march(s,t,HERO_C,2,96)
    s.mel(GL,t,HERO,70,26);s.hit(t+16,112)
    for b in(1,3,5):s.run(FL,t+b*4+2,2,76,98,[5,7,9,10,0,2,4],82,12)
    for i,p in enumerate((65,69,72,77)):s.n(HN,t+29+i*.5,p,.45,112);s.n(TPE,t+29+i*.5,p,.45,100)
    s.roll(TI,41,t+30,2,70,112);s.roll(DR,38,t+30,2,50,108)
    s.len=112;return s

# ---------------- Battle: C minor march, trumpet attack, hero theme, climbing finale ----------------
MA,_=tune('''C4:1 Eb4:.5 F4:.5 G4:2 / F4:.5 Eb4:.5 F4:1 C4:2 / C4:1 Eb4:.5 F4:.5 Ab4:2 / G4:.5 F4:.5 Eb4:1 C4:2
 / F4:1 Ab4:.5 Bb4:.5 C5:2 / Db5:1.5 C5:.5 Ab4:1 F4:1 / G4:3 B4:1 / D5:4''');MA_C='Cm Cm Ab Ab Fm Db G G'.split()
MB,_=tune('''Eb5:1.5 D5:.5 C5:1 G4:1 / F5:1.5 Eb5:.5 D5:1 Bb4:1 / Ab5:1.5 G5:.5 F5:1 Eb5:1 / G5:3 Eb5:.5 F5:.5
 / Ab5:1 C5:1 F5:1 Ab5:1 / G5:2 Eb5:2 / F5:1 Db5:1 Ab5:2 / G5:4''');MB_C='Cm Bb Ab Eb Fm Cm Db G'.split()
MD,_=tune('''C4:1.5 Eb4:.5 Db4:1 Ab4:1 / Db4:1.5 F4:.5 Eb4:1 Bb4:1 / Eb4:1.5 G4:.5 F4:1 C5:1 / F4:1.5 Ab4:.5 G4:1 Db5:1
 / Ab4:1.5 C5:.5 Bb4:1 F5:1 / Bb4:1.5 D5:.5 C5:1 G5:1''');MD_C='Cm Db Cm Db Ab Bb G G'.split()
def battle():
    s=Song(144)
    t=0;s.hit(t,122);s.mel(HN,t,MA,120);s.mel(TB,t,MA,96,-12);s.mel(BR,t,MA,86);march(s,t,MA_C,0,98)
    for b,c in enumerate(MA_C):
        q=chord(c);s.n(TU,t+b*4,q[0]-12 if q[0]-12>=33 else q[0],1.4,100)
        for p in q:s.n(TR,t+b*4,p+12,3.9,66+b*2)
        if b%2:
            for o in(2.5,3,3.5):[s.n(TPE,t+b*4+o,p+12,.3,92) for p in q]
    s.run(VN,t+30,2,62,95,CM,88,14);s.roll(DR,38,t+30,2,60,114)
    t=32;s.hit(t,122);s.mel(TP,t,MB,112);s.mel(VN,t,MB,98,12);s.harm(TPE,t,MB,MB_C,92);s.mel(BR,t,MB,88);pads(s,t,MB_C,0,96);march(s,t,MB_C,0,98)
    for b in range(8):
        r=chord(MB_C[b]);[s.n(HN,t+b*4+o,p,d,106) for o,d,p in((1,.9,r[0]+12),(2,.9,r[2]),(3,.9,r[1]+12))]
    s.run(FL,t+14,2,70,96,CM,80,12);s.run(VN,t+28,4,55,98,[7,9,11,0,2,3,5],92,24);s.roll(TI,43,t+28,4,60,118);s.hit(t+16,108)
    t=64;s.hit(t,126);s.mel(TP,t,HERO,116);s.mel(HN,t,HERO,118,-12);s.mel(BR,t,HERO,94);s.mel(VN,t,HERO,92,12);s.harm(TPE,t,HERO,HERO_C,94);pads(s,t,HERO_C,0,100,True);march(s,t,HERO_C,0,100);s.hit(t+16,114)
    for b in(1,3):s.run(FL,t+b*4+2,2,74,96,EB,82,12)
    t=96;s.hit(t,116);s.mel(HN,t,MD,116);s.mel(TP,t+16,[(a-16,p,l) for a,p,l in MD if a>=16],110);s.mel(TB,t,MD,94,-12);s.mel(BR,t,MD,86);march(s,t,MD_C,0,98)
    for b,c in enumerate(MD_C[:6]):
        q=chord(c);[s.n(CH,t+b*4,p+12,3.9,80+b*5) for p in q]
        for i in range(16):s.n(VN,t+b*4+i/4,[q[0]+24,q[1]+24,q[2]+24,q[1]+24][i%4]+(12 if b>3 else 0),.2,78+b*3,.005)
        if b%2:s.n(DR,t+b*4,57,2,96)
    for b in(6,7):
        for o,d in((0,.4),(.75,.2),(1,.4),(1.5,.4),(2,.4),(2.75,.2),(3,.8)):
            for ch,ps in((TP,(79,)),(TPE,(74,71)),(HN,(62,67)),(TB,(55,59,50)),(TU,(43,)),(BR,(67,71))):[s.n(ch,t+b*4+o,p,d,114 if b==7 else 104,.004) for p in ps]
            s.n(TI,t+b*4+o,43,.4,110);s.n(DR,t+b*4+o,36,.4,104)
    s.run(VN,t+30,2,59,95,CM,96,14);s.run(FL,t+30,2,71,95,CM,84,12);s.roll(DR,38,t+28,4,50,118)
    s.len=128;return s
# ---------------- Sting: phase cleared ----------------
def clear():
    s=Song(132);m,_=tune('G4:.75 Bb4:.25 C5:.5 Eb5:.5 F5:.75 D5:.25 G5:4')
    for ch,tr,v in((TP,0,118),(HN,-12,116),(BR,0,96),(VN,12,96)):s.mel(ch,0,m,v,tr)
    s.harm(TPE,0,m,['Eb','Eb'],92);s.roll(TI,46,0,3,60,112);s.roll(DR,38,2,1,60,112);s.hit(3,124);s.n(TI,3,39,2,124)
    for p in(39,46,51,55,58):s.n(TB,3,p,4,104)
    for p in(63,67,70,75):s.n(CH,3,p,4,104)
    s.run(VN,2.4,.6,70,96,EB,92,8);s.len=12;return s
if __name__=='__main__':
    for n,f in(('title',title),('battle',battle),('clear',clear)):
        s=f();s.write(n+'.mid',1 if n=='clear' else 2);print(n,s.bpm,'bpm',s.len,'beats',round(s.len*60/s.bpm,3),'s',len(s.ev),'notes')
