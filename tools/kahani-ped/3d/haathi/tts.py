import json,numpy as np,soundfile as sf,unicodedata,sys
from kokoro_onnx import Kokoro
from lines import S
k=Kokoro('../../kokoro-v1.0.onnx','../../voices-v1.0.bin');NF=lambda x:unicodedata.normalize('NFD',x)
REP=json.load(open('../../rep.json'))+[['ɡˈãnʋ','ɡˈãːʋ'],['cˈãnd','cˈãːd'],['pːjˈ','pjˈ'],['laːˈunɡaː','laːˈũːɡaː'],['mˌahaː','məhaː'],['bˈãnʈəkˌəɾ','bˈaːnʈkəɾ'],['bˈãnʈ','bˈaːnʈ'],['kʰˌĩcaː','kʰˌĩːcaː'],['xˈʌtmə','xˈʌtəm'],['sˈʊnəkˌəɾ','sˈʊnkəɾ'],['pˈʌhəlˌeː','pˈɛhleː'],['bˈʌɽhətˌi','bˈʌɽʰti'],['ˈʊnɡəlˌi','ˈʊŋɡəlˌi'],['ˈʊcʰəlneː','ʊcʰˈʌlneː'],['bˈãns','bˈãːs'],['sˈũnɽ','sˈũːɽ'],['dˈãnt','dˈãːt'],['pʰˈʌns','pʰˈʌ̃s'],['bˈũndõ','bˈuːndõ'],['ˈĩdɾədʰnʊʂ','ˈɪndɾədʰənˌʊʂ'],['ˈuncaː','ˈũːcaː'],['hˈã!','hˈãː!']]
V=dict(T=('hm_omega',.92,1.0),N=('hf_alpha',1.0,1.22),G=('hf_beta',1.05,1.40),H=('hm_psi',.95,.86))
sr=24000;ch=[];meta=[];n=0
def add(a):
    global n; ch.append(a.astype(np.float32)); n+=len(a)
for name,ls in S:
    s0=n;add(np.zeros(int(.45*sr)));L=[]
    for sp,l,gap in ls:
        p=NF(k.tokenizer.phonemize(l,'hi'))
        for a,b in REP:p=p.replace(NF(a),NF(b))
        print(sp,p,[c for c in p if c not in k.tokenizer.vocab])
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
