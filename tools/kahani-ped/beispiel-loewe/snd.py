import numpy as np,soundfile as sf,json
sr=44100;M={m['name']:m for m in json.load(open('meta.json'))};ms=list(M.values());D=ms[-1]['start']+ms[-1]['frames']/30;N=int(D*sr)
mu=np.zeros(N+sr*5);fx=np.zeros(N+sr*5);rng=np.random.default_rng(1)
T=lambda d:np.arange(int(d*sr))/sr
def mar(f,d=.9): t=T(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*6)+.35*np.sin(2*np.pi*4*f*t)*np.exp(-t*22)+.12*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*45))*np.minimum(1,t*400)
def flute(f,d): t=T(d);e=np.minimum(1,t/.07)*np.minimum(1,(d-t)/.12);v=1+.004*np.sin(2*np.pi*5*t)*np.minimum(1,t*2);ph=2*np.pi*np.cumsum(f*v)/sr;return (np.sin(ph)+.18*np.sin(2*ph)+.02*rng.normal(size=len(t)))*e
def tab(lo): t=T(.3);f=(95 if lo else 290)*(1+.5*np.exp(-t*30));return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*(12 if lo else 26))
def put(b,y,t,g): i=int(t*sr); i>=0 and i<N and b.__setitem__(slice(i,i+len(y)),b[i:i+len(y)]+g*y)
P=[0,2,4,7,9];hz=lambda d,b=261.63:b*2**((P[d%5]+12*(d//5))/12)
beat=60/98
mel=[[4,2,0,2],[3,4,5,3],[4,5,7,4],[3,2,1,2],[0,2,3,4],[5,4,3,2],[4,2,1,0],[1,2,0,0]]
for n,m in M.items():
    s=m['start'];e=s+m['frames']/30;k=0;t=s+.05;calm=n in('late',);ten=n=='well'
    while t<e-.3:
        b=k//8;i=k%8;tense=ten and 6<t-s<24
        sh=-3 if (calm or tense) else 0
        if i%2==0: put(mu,mar(hz(mel[b%8][i//2]+5+sh)),t,.26 if not tense else .15)
        elif not(calm or tense): put(mu,mar(hz(mel[b%8][i//2])),t,.15)
        if i in(0,4): put(mu,mar(hz([0,3,1,0][b%4]-5+sh),1.4),t,.34)
        if not(calm or tense):
            if i in(0,3,6): put(mu,tab(1),t,.3)
            if i in(2,4,5): put(mu,tab(0),t,.10)
        elif i==0: put(mu,tab(1),t,.22)
        if i==0 and b%4==2 and not tense: put(mu,flute(hz(mel[b%8][2]+5+sh),beat*3),t,.07)
        t+=beat/2;k+=1
def pop(f=500): t=T(.16);return np.sin(2*np.pi*np.cumsum(f*(1+1.2*t/.16))/sr)*np.exp(-t*18)
def splash(): t=T(.9);x=rng.normal(size=len(t));x=np.convolve(x,np.ones(9)/9,'same');return x*np.exp(-t*5)*np.minimum(1,t*60)*2
def boing(): t=T(.6);return np.sin(2*np.pi*np.cumsum(260+420*np.sqrt(t/.6))/sr)*np.exp(-t*4)*np.minimum(1,t*200)
A=lambda n,i,j=0:M[n]['start']+M[n]['lines'][i][j]
def roar(d,p=1.):
    t=T(d);f=p*(88+34*np.sin(np.pi*np.minimum(1,t/d*1.3)))*(1+.05*np.sin(2*np.pi*23*t));ph=np.cumsum(f)/sr;x=2*(ph%1)-1;x=x+.6*rng.normal(size=len(t));
    x=np.convolve(x,np.hanning(38)/19,'same');x*=(1+.45*np.sin(2*np.pi*27*t));return x*np.minimum(1,t/.12)*np.minimum(1,(d-t)/.45)
def wind(): t=T(2.2);x=np.convolve(rng.normal(size=len(t)),np.ones(50)/50,'same');return x*np.sin(np.pi*t/2.2)**2*3
put(fx,wind(),A('intro',1),.35)
for i,d in enumerate([5,7,9,10]): put(fx,mar(hz(d,440),1.4),A('intro',1,1)+1.3+i*.09,.3)
put(fx,roar(1.4),A('king',1,1)+.05,.55)
for i in range(6): put(fx,pop(300+30*i),A('food',3)+.2+i*.4,.25)
for i,x in enumerate((.05,.75,1.45)): put(fx,mar(hz(5+i,440)),A('roar',1)+x,.3)
put(fx,roar(2.3),A('roar',1,1)+.1,.6)
for i,d in enumerate([5,7,8,10]): put(fx,mar(hz(d,440),1.2),A('roar',2)+i*.08,.25);put(fx,mar(hz(d+2,440),1.2),A('hare',3)+i*.07,.28)
for i in range(4): put(fx,pop(420),A('hare',0)+.1+i*.45,.18)
put(fx,roar(1.0),A('well',4)+.1,.3);e=roar(2.1,.9)
for k,g in((0,.5),(.28,.28),(.56,.15)): put(fx,e,A('well',4,1)+k,g)
put(fx,boing(),A('well',5)+1.35,.3);put(fx,splash(),A('well',5)+2.15,.6)
for i in range(4): put(fx,tab(1),A('rescue',3)+.2+i*.9,.5)
put(fx,splash(),A('rescue',4)+.5,.3);put(fx,boing(),A('rescue',4)+.4,.25)
for i,d in enumerate([5,7,8,10,12]): put(fx,mar(hz(d,440),1.6),A('outro',4)+3+i*.1,.25);put(fx,mar(hz(d,440),1.4),A('rescue',5)+i*.1,.2)
mu=mu[:N]/np.abs(mu).max()*.8;mu[-int(2*sr):]*=np.linspace(1,0,int(2*sr))
sf.write('music.wav',mu,sr);sf.write('fx.wav',np.clip(fx[:N],-1,1),sr)
