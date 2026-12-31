# after cue.py: speaks the lines with the vocative "bachcho" (no nasal) again and puts them into the same time slots, so that the film timing stays
import json,numpy as np,soundfile as sf,re
src=open('tts.py').read();exec(src[:src.index("sr=24000;ch=[]")])
v,sr=sf.read('voice.wav');C=json.load(open('cue.json'))
for l in C['lines']:
    if 'बच्चों' not in l['text']:continue
    p=NF(k.tokenizer.phonemize(l['text'],'hi'))
    for a,b in REP+[['bˈʌcːõ','bˈʌcːoː']]:p=p.replace(NF(a),NF(b))
    n=int((l['e']-l['s'])*sr);vo,spd,pit=V[l['who']];a,_=k.create(p,voice=vo,speed=spd,is_phonemes=True)
    z=np.where(np.abs(a)>.01)[0];a=a[max(0,z[0]-500):z[-1]+1800];r=len(a)/n
    a,_=k.create(p,voice=vo,speed=spd*r,is_phonemes=True);z=np.where(np.abs(a)>.01)[0];a=a[max(0,z[0]-500):z[-1]+1800]
    a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.11;i=int(l['s']*sr);print(p,round(r,3),len(a)-n)
    m=max(n,len(a));v[i:i+m]=0;v[i:i+len(a)]=a
sf.write('voice.wav',v,sr)
