# original music (6/8 elephant waltz: soft tuba, marimba, glockenspiel, harp, bansuri) and effects for Haathi aur Chuhe, all synthesised
import numpy as np,soundfile as sf,json
from scipy.signal import lfilter,butter
sr=44100;C=json.load(open('cue.json'));cuts=json.load(open('cuts.json'));N=int(C['T']*sr);mu=np.zeros(N+sr*6);fx=np.zeros(N+sr*6);rng=np.random.default_rng(3)
SC={x['name']:(x['s'],x['e']) for x in C['scenes']};L=lambda s,i:[l for l in C['lines'] if l['scene']==s][i]
T=lambda d:np.arange(int(d*sr))/sr
def put(b,y,t,g):
    i=int(t*sr)
    if 0<=i<N:b[i:i+len(y)]+=g*y[:len(b)-i]
def pluck(f,d=1.4,br=.5):
    n=int(sr/f);x=rng.uniform(-1,1,n);x=np.convolve(x,np.ones(3)/3,'same') if br<.6 else x
    e=np.zeros(int(d*sr));e[:n]=x;a=np.zeros(n+2);a[0]=1;a[n]=-.996*br;a[n+1]=-.996*(1-br);y=lfilter([1],a,e);return y/np.abs(y).max()*np.minimum(1,(d-T(d))/.1)
def bell(f,d=1.6): t=T(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*3.2)+.4*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*8)+.15*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*16))*np.minimum(1,t*500)
def flute(f,d):
    t=T(d);e=np.minimum(1,t/.09)*np.minimum(1,(d-t)/.16);v=f*(1+.0045*np.sin(2*np.pi*5.1*t)*np.minimum(1,t*2))*(1-.03*np.exp(-t*18));ph=2*np.pi*np.cumsum(v)/sr;b=lfilter(*butter(2,[f/sr*1.2,min(.9,f/sr*5)],'band'),rng.normal(size=len(t)));return (np.sin(ph)+.22*np.sin(2*ph)+.06*np.sin(3*ph)+.12*b)*e
def drum(lo): t=T(.4);f=(82 if lo else 235)*(1+.6*np.exp(-t*28));return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*(9 if lo else 22))*np.minimum(1,t*900)
def shak(): t=T(.09);return lfilter(*butter(2,.45,'high'),rng.normal(size=len(t)))*np.exp(-t*50)

def marimba(f,d=.7): t=T(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*3.93*f*t)*np.exp(-t*22)+.10*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*50))*np.minimum(1,t*600)
def santoor(f,d=1.5): return .6*pluck(f,d,.5)+.4*pluck(f*1.003,d,.5)
def ghung(): t=T(.22);return sum(np.sin(2*np.pi*fr*t+k) for k,fr in enumerate((5230,6110,7040,8350)))/4*np.exp(-t*24)*np.minimum(1,t*800)

def tuba(f,d=.55): t=T(d);e=np.minimum(1,t/.035)*np.minimum(1,(d-t)/.14)*np.exp(-t*1.2);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*3)+.25*np.sin(6*np.pi*f*t)*np.exp(-t*6)+.10*np.sin(8*np.pi*f*t)*np.exp(-t*9))*e
def harp(f,d=1.8): return pluck(f,d,.72)
def glock(f,d=1.1): t=T(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*5)+.3*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*12)+.08*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*25))*np.minimum(1,t*700)
def pizz(f,d=.35): t=T(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*9)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*15))*np.exp(-t*12)*np.minimum(1,t*600)
# D major for the day, D lydian pentatonic colours in the bamboo, 6/8
BAS=146.83;SCL=[0,2,4,5,7,9,11];hz=lambda d,b=BAS:b*2**((SCL[d%7]+12*(d//7))/12)
MOL=[0,2,3,5,7,8,10];hm=lambda d,b=BAS:b*2**((MOL[d%7]+12*(d//7))/12)
CH=[0,0,3,0,5,3,4,0]
# one bar = 6 eighths
MEL=[[4,None,2,4,None,5],[7,None,4,2,None,None],[5,None,3,5,None,7],[4,None,None,2,1,0],[7,None,9,8,None,7],[5,None,7,5,None,3],[4,None,5,4,None,1],[2,None,1,0,None,None]]
TAKT=.62;tD=L('stadt',2)['s']+.45;tS=L('stadt',6)['s']+.75
# scene: eighth, density, scale, start phase
ST=dict(intro=(.215,1,hz),stadt=(TAKT/3,2,hz),wald=(.235,0,hz),lauf=(.150,3,hz),jaal=(.205,1,hz),see=(.190,4,hz),outro=(.215,3,hz))
jc=L('jaal',2);tK=L('jaal',3)['s']+.62;wn=L('wald',0)['s']-.45+4.45;sl=L('stadt',10)
for n,(s,e) in SC.items():
    q,den,H=ST[n];t=s+.05;k=0
    if n=='stadt':k0=int((tD-s)/q);t=tD-k0*q;k=(-k0)%48
    while t<e-.35:
        b=(k//6)%8;i=k%6;c=CH[b];D=den;G=H;ra=1.
        if n=='stadt':
            D=5 if tD<t<tS else 2
            if tS<t<L('stadt',7)['s']+.6:D=-1
            if t>sl['s']-.2:D=6
        if n=='wald':
            if t>wn-.1:G=hm
            if t>L('wald',2)['e']-.1:D=-1
        if n=='jaal':
            if t<jc['s']-.2:G=hm if t<L('jaal',1)['s']-.2 else hz
            if jc['s']<t<tK-.5:D=7
            if tK-.5<=t<tK+.15:D=-1
            if t>tK+.15:D=3
            if t>L('jaal',4)['s']:D=0
        if n=='see' and t<L('see',1)['s']-.3:D=0
        if D<0:t+=q;k+=1;continue
        m=MEL[b][i]
        if D in(0,1):
            a=[0,2,4,7,4,2][i];put(mu,harp(G(c+a),1.9),t,.20 if i else .27)
            if m is not None and (D==1 or i%3==0):put(mu,bell(G(m+7),1.8),t,.07)
            if D==0 and i==0 and b%2==0:put(mu,flute(G(MEL[b][0]+7),q*3),t,.08);put(mu,flute(G((MEL[b][3] or 2)+7),q*2.8),t+q*3,.07)
        elif D in(2,3,5):
            if i==0:put(mu,tuba(G(c)/2,.5),t,.34 if D==5 else .24)
            if i==3:put(mu,tuba(G(c+4)/2 if c<4 else G(c-3)/2,.42),t,.28 if D==5 else .19)
            if i in(1,2,4,5) and i%3==1 or D==3 and i in(2,5):put(mu,pizz(G(c+2)*2),t,.09);put(mu,pizz(G(c+4)*2),t,.08)
            if m is not None:
                if D==5:put(mu,marimba(G(m)*2),t,.17);put(mu,flute(G(m+7),q*1.7),t,.055)
                else:put(mu,marimba(G(m)*2),t,.20);put(mu,glock(G(m)*4,.9),t,.045)
            if i==0:put(mu,drum(1),t,.20)
            if i in(2,3,5):put(mu,drum(0),t,.07)
            if i%3==0:put(mu,shak(),t,.05)
        elif D==4:
            a=[0,4,7,9,7,4][i];put(mu,harp(G(c+a),1.6),t,.20)
            if i==0:put(mu,tuba(G(c)/2,.7),t,.20);put(mu,drum(1),t,.18)
            if m is not None:put(mu,flute(G(m+7),q*(3 if MEL[b][(i+1)%6] is None else 1.2)),t,.085);put(mu,glock(G(m)*4),t,.06)
            if i in(2,5):put(mu,shak(),t,.05)
        elif D==6:                                   # tiptoe
            if i==0:put(mu,pizz(hz(c)),t,.26)
            if i==3:put(mu,pizz(hz(c+4)),t,.22)
            if i in(2,5) and b%2==0:put(mu,glock(hz(c+[7,9][i==5])*2,.5),t,.05)
        elif D==7:                                   # gnawing: a quick tick-tack
            put(mu,pizz(hz(c+[0,2,4,2,4,5][i])*2,.22),t,.10);put(mu,marimba(hz(c if i%2==0 else c+4),.3),t,.12)
            if i%3==0:put(mu,drum(1),t,.14)
        t+=q;k+=1
# ---- effects
def noise(d,lo,hi): return lfilter(*butter(2,[lo/(sr/2),hi/(sr/2)],'band'),rng.normal(size=int(d*sr)))
def splash(k=1.): t=T(1.3);return (noise(1.3,300,3500)*np.exp(-t*4.5)*1.6+noise(1.3,80,400)*np.exp(-t*7)*2)*np.minimum(1,t*70)*k
def boing(a=240,b=520,d=.45): t=T(d);return np.sin(2*np.pi*np.cumsum(a+(b-a)*np.sqrt(t/d))/sr)*np.exp(-t*5)*np.minimum(1,t*200)
def blub(f=300): t=T(.13);return np.sin(2*np.pi*np.cumsum(f*(1+1.5*t/.13))/sr)*np.exp(-t*16)*np.minimum(1,t*300)
def whoosh(d=.5): t=T(d);return noise(d,500,2600)*np.sin(np.pi*t/d)**2*1.4
def step(): t=T(.09);return noise(.09,90,700)*np.exp(-t*45)*2.2
def chirp(f): t=T(.13);return np.sin(2*np.pi*np.cumsum(f*(1+.22*np.sin(2*np.pi*13*t)))/sr)*np.sin(np.pi*t/.13)**2
def cricket(): t=T(.42);return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*26*t)>.1)*np.sin(np.pi*t/.42)
def shimmer(t,g=.2,b=5):
    for i,d in enumerate([0,2,4,7,9,11]):put(fx,bell(hz(b+d,293.66)*1,1.6),t+i*.075,g*(.7+.1*(i%3)))

wind=lambda d:noise(d,150,800)*np.sin(np.pi*T(d)/d)**2
def munch(t,n=4,g=.3):
    for k in range(n):
        for j in range(3):x=T(.05);put(fx,noise(.05,900,4200)*np.exp(-x*70)*2.2,t+k*.30+j*.028,g*(1-.2*j))
def clink(t,g=.2): put(fx,bell(1870,.9)+.6*bell(2630,.9),t,g)
def twang(d=.35,a=150,b=260): t=T(d);return np.sin(2*np.pi*np.cumsum(a+(b-a)*t/d+18*np.sin(2*np.pi*17*t))/sr)*np.sin(np.pi*t/d)

def stampf(g,t): x=T(.5);put(fx,np.sin(2*np.pi*np.cumsum(52+70*np.exp(-x*30))/sr)*np.exp(-x*9)*np.minimum(1,x*400)+.5*noise(.5,60,260)*np.exp(-x*16),t,g)
def klirr(t,g=.05):
    for j,f in enumerate((1560,2090,2480)):put(fx,bell(f,.3)*np.exp(-T(.3)*9),t+.03*j,g)
def wood(t,g=.2,f=900): x=T(.10);put(fx,(np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*1.53*x))*np.exp(-x*55),t,g)
def nage(t,g=.25):
    for j in range(3):x=T(.045);put(fx,noise(.045,1200,5200)*np.exp(-x*75)*2.2,t+j*.033,g*(1-.2*j))
def glocke(t,g=.10):
    for f,a in((1180,1),(2370,.5),(3550,.3)):put(fx,bell(f,1.2)*a,t,g)
def troete(t,d=1.25,g=.34):
    x=T(d);f=(250+150*np.minimum(1,x/.22)+22*np.sin(2*np.pi*6.5*x)*np.minimum(1,x/.4)-60*np.maximum(0,(x-d+.3)/.3));ph=2*np.pi*np.cumsum(f)/sr;y=sum(np.sin(h*ph)*a for h,a in((1,1),(2,.75),(3,.55),(4,.35),(5,.22),(6,.12)))
    y=y*(1+.12*np.sin(2*np.pi*29*x))*np.minimum(1,x/.07)*np.minimum(1,(d-x)/.22)/2.2;put(fx,y,t,g);put(fx,y,t+.33,g*.22);put(fx,y,t+.62,g*.10)
def vogel(s,e,g=.045):
    t=s+.3
    while t<e:
        f=2500+900*rng.random()
        for j in range(2+int(rng.random()*3)):put(fx,chirp(f*(1+.06*j)),t+j*.16,g)
        t+=1.3+rng.random()*1.9
St=lambda s,i:L(s,i)['s'];En=lambda s,i:L(s,i)['e']
vogel(0,3);vogel(SC['stadt'][0],tD-.3);vogel(SC['wald'][0],wn-1,.035);vogel(SC['see'][0],SC['see'][1]-1);vogel(SC['outro'][0],SC['outro'][1]-2)
put(fx,whoosh(.5),.45,.12)
for x in(2.42,2.85,3.18):stampf(.55,St('intro',1)+x+.1);klirr(St('intro',1)+x+.12,.02)
for k in range(4):stampf(.20,cuts[2]+.1+k*.314)
put(fx,boing(320,620,.35),St('intro',2)+2.75,.14);shimmer(St('intro',2)+1.1,.08)
shimmer(cuts[3]+.1,.10);put(fx,whoosh(.5),cuts[4]+.05,.14);put(fx,boing(360,640,.3),cuts[4]+1.05,.12)
put(fx,boing(300,700,.45),cuts[5]+.02,.18);put(fx,step(),cuts[5]+.55,.4)
t=tD;n=0
while t<tS+.05:
    cl=t>cuts[8];stampf(.62 if n<6 else .50,t);klirr(t+.05,.035 if t<cuts[9] else .02)
    if n<7:put(fx,boing(280+40*(n%3),480+50*(n%3),.28),t+.03,.09)
    for j in range(3):wood(t+.30+.04*j,.05,700+160*j)
    if cl:glocke(t+.1,.035)
    t+=TAKT;n+=1
a=St('stadt',6);put(fx,boing(340,700,.3),cuts[10]+.03,.14);put(fx,boing(360,720,.3),a+1.0,.12);glocke(tS+.1,.05)
put(fx,boing(420,230,.4),St('stadt',7)+.05,.13);put(fx,whoosh(.5),St('stadt',7)+.5,.12);shimmer(St('stadt',8)+2.6,.07)
glocke(St('stadt',9)+1.4,.05);glocke(St('stadt',9)+1.75,.04);shimmer(cuts[15]+1.1,.12)
t=sl['s']-.31;n=0
while t<SC['stadt'][1]-.5:
    stampf(.13,t);wood(t,.05,520+60*(n%2))
    if n%2:glocke(t+.05,.012)
    t+=TAKT;n+=1
w=SC['wald'][0]
t=T(5.6);put(fx,noise(5.6,900,5200)*(.5+.5*np.sin(2*np.pi*.35*t))*np.sin(np.pi*t/5.6),w,.07)
for k in range(6):stampf(.16,w+.1+k*.507)
put(fx,whoosh(.7),w+3.95,.34);put(fx,step(),w+4.47,.6);put(fx,twang(.4,190,110),w+4.5,.14);stampf(.28,w+4.47)
for k in range(5):put(fx,twang(.22,150+12*(k%2),120),St('wald',1)+1.5+k*.28,.07)
glocke(St('wald',1)+1.6,.05);glocke(St('wald',1)+2.2,.05)
put(fx,whoosh(.5),St('wald',2)+1.3,.14);troete(En('wald',2)+.15,1.35)
troete(SC['lauf'][0]-.15,.9,.07);put(fx,boing(360,640,.28),St('lauf',0)-.15,.11)
t=cuts[24]
while t<cuts[26]+.8:wood(t,.07,620+300*rng.random());t+=.075+.02*rng.random()
t=cuts[26]
clink(St('jaal',1)+1.95,.10);shimmer(St('jaal',1)+2.0,.06,9)
t=St('jaal',2)+.5
while t<tK-.45:nage(t,.17);t+=.419
for x in(2.05,2.5,2.95):nage(St('jaal',2)+x,.30)
for k in range(3):b=En('jaal',2)+.45+k*.62;put(fx,drum(1),b,.40);nage(b,.34);nage(b+.28,.22)
x=T(.25);put(fx,noise(.25,500,4200)*np.exp(-x*26)*1.8,tK,.55);put(fx,twang(.45,120,300),tK+.02,.20);put(fx,whoosh(.6),tK+.05,.28);shimmer(tK+.45,.16);stampf(.45,tK+.97);troete(tK+1.15,.55,.13);glocke(tK+1.0,.07)
for k in range(4):put(fx,boing(360+30*k,640,.22),tK+.3+k*.22,.06)
shimmer(St('jaal',5)-.2,.09,4);shimmer(En('jaal',5)-.2,.13,7)
e0=SC['see'][0];t=T(4.6);put(fx,noise(4.6,250,1500)*(.55+.45*np.sin(2*np.pi*.8*t))*np.sin(np.pi*t/4.6),e0,.16)
for k in range(6):put(fx,splash(.5)[:int(.8*sr)]*np.minimum(1,(.8-T(.8))/.3),e0+.1+k*.628,.06)
shimmer(e0+.3,.11);a=St('see',1)
for x in(1.05,1.5):put(fx,boing(360,700,.28),a+x,.12)
sb=St('see',2)+.75;d=SC['see'][1]-sb;t=T(d);put(fx,noise(d,900,6500)*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.6)*(.7+.3*np.sin(2*np.pi*3.1*t)),sb,.15);troete(sb-.05,.6,.10)
for k in range(3):shimmer(St('see',2)+1.7+k*.75,.13,5+2*k)
for k in range(7):put(fx,blub(420+70*(k%3)),En('see',2)+.2+k*.33,.07)
o=SC['outro'][0];shimmer(o+.2,.11);put(fx,wind(5),cuts[43],.20);nage(cuts[40]+.05,.26);nage(cuts[40]+.4,.26);nage(cuts[40]+.72,.22);clink(cuts[40]+1.4,.09);shimmer(cuts[40]+1.45,.07,9);glocke(cuts[41]+.3,.05);shimmer(En('outro',4)+.1,.16)
# small room for the music
z=mu.copy()
for d,g in((.031,.22),(.047,.18),(.083,.13),(.131,.09)):k=int(d*sr);z[k:]+=g*mu[:-k]
z=z[:N]/np.abs(z).max()*.8;z[-int(2*sr):]*=np.linspace(1,0,int(2*sr));z[:2000]*=np.linspace(0,1,2000)
sf.write('music.wav',z,sr);fx=fx[:N];fx[-sr:]*=np.linspace(1,0,sr);print('fx peak',np.abs(fx).max());sf.write('fx.wav',np.tanh(fx),sr)
