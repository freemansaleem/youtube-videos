# original music (4/4 swing, santoor, marimba, bansuri, dholak, ghungroo) and effects for Do Billiyan aur Bandar, all synthesised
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
# khamaj-like scale on G for the day, pentatonic for the evening
BAS=196.0;SCL=[0,2,4,5,7,9,10];hz=lambda d,b=BAS:b*2**((SCL[d%7]+12*(d//7))/12)
PEN=[0,2,3,5,7,9,10];hm=lambda d,b=BAS:b*2**((PEN[d%7]+12*(d//7))/12)
CH=[0,0,3,4,0,5,4,0]
MEL=[[4,None,5,4,2,None,0,2],[4,None,7,None,5,4,2,None],[3,4,5,None,7,None,5,3],[4,None,2,None,1,2,None,None],[7,None,8,7,5,None,4,5],[7,None,5,4,2,None,4,None],[5,4,3,None,2,1,None,1],[0,None,2,4,7,None,None,None]]
ST=dict(intro=(.225,1,hz),hof=(.195,2,hz),feld=(.180,3,hz),abend=(.285,0,hm),outro=(.190,3,hz))
for n,(s,e) in SC.items():
    q,den,H=ST[n];t=s+.05;k=0
    while t<e-.35:
        b=(k//8)%8;i=k%8;c=CH[b];sw=.16*q if i%2 else 0;tt=t+sw;D=den;G=H
        if n=='abend' and t>L('abend',4)['e']-.4:D=1;G=hz
        if n=='abend' and t>L('abend',7)['s']-.3:D=3
        if n=='feld' and t<L('feld',0)['s']+3.4:D=0                                      # sleeping monkey
        if n=='feld' and L('feld',10)['s']+1.0<t<L('feld',10)['e']+.3:t+=q;k+=1;continue   # room for "bas bas bas"
        if n=='feld' and L('feld',5)['e']<t<L('feld',6)['s']-.1:                            # waiting for the children
            if i%2==0:put(mu,marimba(hz(4 if i%4 else 0)*2,.4),t,.16)
            t+=q;k+=1;continue
        if i%4==0:put(mu,santoor(G(c+(0 if i==0 else 4))/2,1.7),tt,.32)
        if D and i%4==2:put(mu,santoor(G(c+2),.9),tt,.12);put(mu,santoor(G(c+4),.9),tt,.10)
        m=MEL[b][i]
        if m is not None:
            if D==0:
                if i%2==0:put(mu,bell(G(m)*2,2.2),tt,.075)
            elif D==1:put(mu,santoor(G(m)*2,1.3),tt,.17)
            elif D==2:put(mu,marimba(G(m)*2),tt,.24)
            else:put(mu,marimba(G(m)*2),tt,.20);put(mu,santoor(G(m)*2,.8),tt,.10)
        if i==0 and b in((3,7) if D<3 else (1,3,5,7)):put(mu,flute(G(MEL[b][0])*2,q*3),tt,.075);put(mu,flute(G(MEL[b][2] or 2)*2,q*3.4),tt+q*3,.07)
        if D>=2:
            if i in(0,3,6):put(mu,drum(1),tt,.26 if i==0 else .17)
            if i in(2,4,5,7):put(mu,drum(0),tt,.09)
            if i%2==0:put(mu,ghung(),tt,.035)
        elif D==1 and i in(0,4):put(mu,drum(1),tt,.13)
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
for s,e in((0,3),(SC['hof'][0],SC['hof'][0]+9),(SC['feld'][0],SC['feld'][0]+4),(SC['outro'][0],SC['outro'][1]-1)):
    t=s+.3
    while t<e:
        f=2500+900*rng.random()
        for j in range(2+int(rng.random()*3)):put(fx,chirp(f*(1+.06*j)),t+j*.16,.05)
        t+=1.2+rng.random()*1.8
put(fx,whoosh(1.6),cuts[1]+.2,.20);shimmer(cuts[1]+1.2,.09);shimmer(L('intro',2)['e']-.1,.13)
put(fx,whoosh(.6),cuts[3]+.05,.22);put(fx,step(),cuts[3]+1.31,.3)
for k in range(4):put(fx,ghung(),cuts[3]+1.0+k*.22,.11)
put(fx,boing(300,560,.35),cuts[4]+.02,.14);shimmer(cuts[5]+.2,.09)
for k in range(8):put(fx,step(),cuts[6]+.05+k*.21,.22)
shimmer(cuts[7]+.2,.12);put(fx,whoosh(.35),cuts[8]+.1,.2);put(fx,boing(260,420,.25),cuts[9]+.02,.14)
for k in range(6):put(fx,twang(.32,130+8*k,230+16*k),cuts[10]+.1+k*.42,.10)
c=cuts[11];put(fx,boing(200,900,.6),c,.28);put(fx,whoosh(1.2),c+.1,.26);put(fx,step(),c+.36,.5);put(fx,step(),c+.42,.45)
for k in range(9):put(fx,whoosh(.16),cuts[12]+.05+k*.28,.10)
P=SC['feld'][0]+4.35
t=T(.9)
for x in(cuts[12]+.6,cuts[12]+2.2,):put(fx,noise(.9,120,420)*np.sin(np.pi*t/.9)**2*(.6+.4*np.sin(2*np.pi*24*t)),x,.16)
put(fx,np.sin(2*np.pi*np.cumsum(1400-900*T(.6)/.6)/sr)*np.sin(np.pi*T(.6)/.6),P-.62,.05);put(fx,boing(420,180,.4),P,.30);put(fx,step(),P,.6)
shimmer(L('feld',3)['s']+1.05,.14);clink(L('feld',3)['s']+1.25,.10)
a=L('feld',4)['s'];x=T(.28);put(fx,noise(.28,600,3800)*np.linspace(.3,1,len(x))*np.exp(-x*3),a+1.12,.30)
clink(cuts[18]+.45,.13);clink(cuts[18]+1.15,.10)
a=L('feld',5)['s']
for i in(0,1):put(fx,blub(420+160*i),a+.75+.35*i,.3)
for k in range(4):put(fx,blub(520+40*(k%2)),cuts[20]+.35+k*.45,.16)
clink(L('feld',6)['s']+1.25,.10);munch(cuts[22]+.3,4,.32);clink(L('feld',7)['s']+.35,.12);put(fx,boing(420,240,.4),L('feld',7)['s']+.4,.14)
clink(L('feld',8)['s']+.95,.10);munch(L('feld',8)['e']+.42,4,.32)
m=L('feld',9)['s']+.15
for k in range(6):clink(m+k*.62+.12,.07);munch(m+k*.62+.28,1,.30);put(fx,whoosh(.3),m+k*.62,.10)
b=L('feld',10)['s']+1.15
for k in range(3):put(fx,drum(1),b+k*.62,.5);put(fx,step(),b+k*.62+.34,.35)
put(fx,boing(360,200,.5),cuts[27]+.85,.16)
a=L('feld',12)['s']
for k in range(3):put(fx,drum(1),a+1.75+k*.36,.22)
put(fx,blub(170)+.6*blub(120),L('feld',12)['e']+.25,.35)
t=SC['abend'][0]+.2
while t<SC['abend'][1]:put(fx,cricket(),t,.018);t+=.8+.35*rng.random()
shimmer(L('abend',2)['e']-.35,.11,3);shimmer(L('abend',3)['s']+1.2,.07,2);shimmer(cuts[36]+.15,.17)
clink(L('abend',5)['s']+.55,.12);clink(L('abend',5)['s']+1.95,.12);shimmer(L('abend',5)['s']+2.6,.13,7)
shimmer(L('abend',6)['s']+1.7,.10);shimmer(L('abend',7)['s'],.14,4);shimmer(L('abend',7)['s']+1.4,.14,7);shimmer(L('abend',7)['e']+.3,.12,9)
shimmer(SC['outro'][0]+.2,.12);put(fx,wind(5),cuts[43],.22);put(fx,boing(300,520,.3),cuts[42]+.3,.10);shimmer(L('outro',3)['e']+.1,.16)
# small room for the music
z=mu.copy()
for d,g in((.031,.22),(.047,.18),(.083,.13),(.131,.09)):k=int(d*sr);z[k:]+=g*mu[:-k]
z=z[:N]/np.abs(z).max()*.8;z[-int(2*sr):]*=np.linspace(1,0,int(2*sr));z[:2000]*=np.linspace(0,1,2000)
sf.write('music.wav',z,sr);fx=fx[:N];fx[-sr:]*=np.linspace(1,0,sr);print('fx peak',np.abs(fx).max());sf.write('fx.wav',np.clip(fx,-1,1),sr)
