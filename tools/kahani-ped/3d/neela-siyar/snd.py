# original music (6/8, plucked strings, flute, bells, hand drum) and effects for Neela Siyar, all synthesised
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
SCL=[0,2,4,5,7,9,11];hz=lambda d,b=293.66:b*2**((SCL[d%7]+12*(d//7))/12)   # D major
MIN=[0,2,3,5,7,9,10];hm=lambda d,b=293.66:b*2**((MIN[d%7]+12*(d//7))/12)
CH=[0,3,4,0,5,3,4,0];MEL=[[4,5,4,2],[3,4,5,7],[8,7,5,4],[4,2,1,0],[5,7,9,7],[5,4,3,5],[4,3,2,1],[0,2,4,7]]
# style per scene: tempo of the eighth, density, scale, transpose
ST=dict(intro=(.235,1,hz,0),village=(.215,2,hz,0),forest=(.195,3,hz,0),moon=(.30,0,hm,0),rain=(.225,1,hz,0),outro=(.205,3,hz,0))
for n,(s,e) in SC.items():
    q,den,H,tr=ST[n];t=s+.05;k=0
    while t<e-.4:
        b=(k//6)%8;i=k%6;c=CH[b];sad=(n=='moon' and L('moon',4)['e']<t) ;fear=n=='forest' and t>L('forest',6)['s']-.2;quiet=n=='moon' or fear;G=hm if (fear or sad) else H
        howl=n=='moon' and (L('moon',1)['s']-.3<t<L('moon',1)['e'] or L('moon',3)['s']-.3<t<L('moon',4)['e']+.4)
        if i in((0,2,3,5) if den>1 else (0,3)):put(mu,pluck(G([c,c+4,c+2,c+4][(0,2,3,5).index(i)] if den>1 else (c if i==0 else c+4))/2,1.5,.5),t,.30 if not howl else .16)
        if i==0:put(mu,pluck(G(c)/4,1.9,.5),t,.34 if not howl else .2)
        if not howl and not(quiet and k%12>5):
            if den>0 and i in(0,2,3,5):put(mu,bell(G(MEL[b][(0,2,3,5).index(i)])*(2 if den<3 else 1),1.2) if den!=2 else pluck(G(MEL[b][(0,2,3,5).index(i)]),1.1,.8),t,.10 if den!=2 else .17)
            if den==0 and i in(0,4):put(mu,bell(G(MEL[b][i//2])*2,2.2),t,.09)
        if not howl and i==0 and b in((2,3,6,7) if den<3 else (4,5,6)):put(mu,flute(G(MEL[b][0])*(1 if den else 1),q*3.0),t,.085);put(mu,flute(G(MEL[b][2]),q*2.8),t+q*3,.085)
        if den>1 and not fear:
            if i==0:put(mu,drum(1),t,.30)
            if i in(2,3,5):put(mu,drum(0),t,.09)
            put(mu,shak(),t,.035 if i%3 else .06)
        elif den==1 and i==0:put(mu,drum(1),t,.16)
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
put(fx,wind(5),.2,.35);put(fx,whoosh(1.6),cuts[1]+.2,.22);shimmer(L('intro',1)['e']+.15,.10);shimmer(L('intro',2)['e']-.2,.14)
for k in range(13):put(fx,step(),cuts[3]+.4+k*.37,.22)
for k in range(4):put(fx,step(),cuts[4]+1.3+k*.42,.26)
c=cuts[5];put(fx,boing(230,480),c+1.75,.20);put(fx,step(),c+2.17,.5)
vF=L('village',1)['e']-.62;put(fx,boing(300,760,.55),vF-.1,.22);put(fx,splash(),vF+.42,.55)
q=L('village',2)['s']
for i in range(9):put(fx,blub(240+45*(i%4)),vF+1.65+i*.13+.05*(i%2),.22)
for i in range(4):put(fx,blub(330+40*i),q+.75+i*.17,.2)
q=L('village',3)['s'];put(fx,splash(.6),q-.05,.35);put(fx,boing(280,640,.4),q-.05,.2);shimmer(L('village',3)['e']-.1,.12)
c=cuts[10];x=noise(1.0,700,4200)*(np.abs(np.sin(2*np.pi*4.3*T(1.0))))*np.sin(np.pi*T(1.0))*1.2;put(fx,x,c+1.05,.28)
for k in range(7):put(fx,step(),c+2.75+k*.24,.26)
# morning birds
for s,e in((SC['forest'][0],SC['forest'][1]-7),(SC['outro'][0],cuts[32]),(cuts[33],SC['outro'][1]-1)):
    t=s+.2
    while t<e:
        f=2300+900*rng.random()
        for j in range(2+int(rng.random()*3)):put(fx,chirp(f*(1+.06*j)),t+j*.16,.055)
        t+=1.1+rng.random()*1.7
c=cuts[11];put(fx,boing(200,430),c+1.5,.13);put(fx,boing(150,320),c+1.8,.13)
c=cuts[14];put(fx,whoosh(.5),c+.1,.25);put(fx,step(),c+.6,.55);shimmer(L('forest',3)['s']+1.3,.10)
shimmer(cuts[16]+.1,.15);[put(fx,whoosh(.45),cuts[16]+.5+k*.92,.12) for k in range(4)]
put(fx,boing(420,240,.5),L('forest',6)['e']-.1,.12)
# night
t=SC['moon'][0]+.2
while t<SC['moon'][1]:put(fx,cricket(),t,.022);t+=.75+.3*rng.random()
shimmer(cuts[18]+.5,.09,3);put(fx,whoosh(.6),L('moon',4)['s']+1.5,.12);put(fx,step(),L('moon',4)['s']+2.2,.3)
put(fx,boing(330,560,.3),cuts[23]+.02,.12)
# rain
s,e=cuts[25]+.5,cuts[29]+.4;d=e-s;t=T(d);r=(noise(d,900,7000)*.5+noise(d,250,900)*.35)*np.minimum(1,t/1.2)*np.minimum(1,(d-t)/3.2);put(fx,r,s,.13)
t=s
while t<e-2.5:put(fx,blub(500+900*rng.random()),t,.05);t+=.05+.13*rng.random()
l=L('rain',0)
for k in range(3):put(fx,blub(620+90*k),l['s']+1.45+k*.42,.25)
shimmer(cuts[26]+.9,.13);shimmer(cuts[26]+2.0,.13,7);b=L('rain',3)['e']-.1
for k in range(3):put(fx,boing(230+40*k,470+60*k,.35),b+.05+k*.5,.13)
shimmer(b,.14)
shimmer(SC['outro'][0]+.2,.13);put(fx,wind(5),cuts[33],.25)
for k in range(3):put(fx,step(),L('outro',2)['s']+1.1+k*.18,.4)
shimmer(L('outro',3)['e']+.1,.17)
# small room for the music
z=mu.copy()
for d,g in((.031,.22),(.047,.18),(.083,.13),(.131,.09)):k=int(d*sr);z[k:]+=g*mu[:-k]
z=z[:N]/np.abs(z).max()*.8;z[-int(2*sr):]*=np.linspace(1,0,int(2*sr));z[:2000]*=np.linspace(0,1,2000)
sf.write('music.wav',z,sr);fx=fx[:N];fx[-sr:]*=np.linspace(1,0,sr);print('fx peak',np.abs(fx).max());sf.write('fx.wav',np.clip(fx,-1,1),sr)
