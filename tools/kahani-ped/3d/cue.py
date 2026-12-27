"""python3 cue.py <folder>: voice.wav + meta.json (from tts.py) -> cue.json with T, lines [{scene,who,s,e,text}] and env (loudness per frame, 24 fps) for the mouths"""
import sys,json,numpy as np,soundfile as sf
f=sys.argv[1];v,sr=sf.read(f+'/voice.wav');m=json.load(open(f+'/meta.json'));T=len(v)/sr
L=[dict(scene=x['name'],who=w,s=round(x['start']+a,3),e=round(x['start']+b,3),text=t) for x in m for a,b,w,t in x['lines']]
E=[round(float(np.sqrt(np.mean(v[int(i/24*sr):int((i+1.5)/24*sr)]**2)+1e-12)),4) for i in range(int(T*24))]
json.dump(dict(T=T,scenes=[dict(name=x['name'],s=x['start'],e=x['start']+x['frames']/30) for x in m],lines=L,env=E),open(f+'/cue.json','w'),ensure_ascii=False)
