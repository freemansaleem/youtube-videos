import json,numpy as np,soundfile as sf,unicodedata,sys
from kokoro_onnx import Kokoro
from lines import S
k=Kokoro('../../kokoro-v1.0.onnx','../../voices-v1.0.bin');NF=lambda x:unicodedata.normalize('NFD',x)
REP=json.load(open('../../rep.json'))+[['ɡˈãnʋ','ɡˈãːʋ'],['cˈãnd','cˈãːd'],['pːjˈ','pjˈ'],['laːˈunɡaː','laːˈũːɡaː'],['mˌahaː','məhaː']]
V=dict(T=('hm_omega',.92,1.0),J=('hf_beta',.95,1.16),C=('hf_alpha',.97,1.05),B=('hm_psi',.97,.84))
def howl(kind):
    # soft sung howl: two or three gliding notes through a vowel filter
    sr=24000;rng=np.random.default_rng(5)
    def one(d,f0,f1,f2,g=1.):
        t=np.arange(int(d*sr))/sr;x=t/d
        f=np.interp(x,[0,.16,.30,.75,1],[f0,f1*.97,f1,f1*.98,f2])*(1+.012*np.sin(2*np.pi*5.4*t)*np.clip((x-.3)*4,0,1))
        ph=2*np.pi*np.cumsum(f)/sr;o=np.interp(x,[0,.2,.35,1],[420,560,760,430]);y=0
        for h in range(1,11):
            fr=f*h;a=1/(1+((fr-o)/260)**2)+.30/(1+((fr-1150)/330)**2)+.04/h;y=y+a*np.sin(h*ph)
        e=np.minimum(1,t/.07)*np.minimum(1,(d-t)/.30)*(.75+.25*np.sin(np.pi*x));return g*y*e*(1+.02*rng.normal(size=len(t)))
    def seq(ns,gap):
        L=[]
        for n in ns:L+=[one(*n),np.zeros(int(gap*sr))]
        return np.concatenate(L)
    if kind=='far':
        a=seq([(1.0,300,440,360),(1.3,330,523,390)],.12);b=np.concatenate([np.zeros(int(.35*sr)),seq([(1.0,370,554,440),(1.2,392,622,466)],.12)]);n=max(len(a),len(b));y=np.zeros(n+sr//2);y[:len(a)]+=a;y[:len(b)]+=.7*b
        z=y.copy()
        for d,g in((.13,.45),(.27,.3),(.43,.2)):k=int(d*sr);z[k:]+=g*y[:-k]
        return z*.5
    if kind=='solo': return seq([(.75,330,494,415),(.95,370,587,440)],.10)
    return seq([(.6,370,554,466),(1.75,392,659,440)],.10)
sr=24000;ch=[];meta=[];n=0
def add(a):
    global n; ch.append(a.astype(np.float32)); n+=len(a)
for name,ls in S:
    s0=n;add(np.zeros(int(.45*sr)));L=[]
    for sp,l,gap in ls:
        if sp=='U':
            a=howl(l);a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*(.055 if l=='far' else .10);L.append([(n-s0)/sr,(n-s0+len(a))/sr,sp,l]);add(a);add(np.zeros(int(gap*sr)));continue
        p=NF(k.tokenizer.phonemize(l,'hi'))
        for a,b in REP:p=p.replace(NF(a),NF(b))
        print(sp,p)
        v,spd,pit=V[sp];a,_=k.create(p,voice=v,speed=spd/ (pit if pit!=1 else 1),is_phonemes=True)
        z=np.where(np.abs(a)>.01)[0];a=a[max(0,z[0]-500):z[-1]+1800]
        if pit!=1: a=np.interp(np.arange(0,len(a)-1,pit),np.arange(len(a)),a)
        a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.11
        L.append([(n-s0)/sr,(n-s0+len(a))/sr,sp,l]);add(a);add(np.zeros(int(gap*sr)))
    add(np.zeros(int(.25*sr)));fr=-(-(n-s0)*30//sr);add(np.zeros(fr*sr//30-(n-s0)))
    meta.append(dict(name=name,start=s0/sr,frames=fr,lines=L))
a=np.concatenate(ch);sf.write('voice.wav',a,sr)
F=len(a)*30//sr;env=[float(np.sqrt(np.mean(a[i*800:(i+1)*800]**2))) for i in range(F)]
json.dump(meta,open('meta.json','w'),ensure_ascii=False,indent=1);json.dump(env,open('env.json','w'))
print('TOTAL',len(a)/sr)
for m in meta:print(m['name'],round(m['start'],1),m['frames']/30,[round(x[0],1) for x in m['lines']])
