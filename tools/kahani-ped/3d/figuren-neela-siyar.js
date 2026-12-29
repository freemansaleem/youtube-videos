// Characters of "Neela Siyar": jackal() can be dyed blue (DYE), champa() elephant, bholu() sloth bear, ped() storyteller tree
import {T,fur,ell,at,ball,cap,eye,mouth,std,foliage,rnd} from '/kit.js';
const V=(x,y,z)=>new T.Vector3(x,y,z);
// everything below world height DYE.line is blue: 9 = all blue, -1 = natural coat
const mixc=(a,b,t)=>new T.Color(a).lerp(new T.Color(b),Math.max(0,Math.min(1,t)));
// soft cheek glow painted into the fur
const blush=(f,x0,y0,r,c,k=.6)=>(x,y,z)=>{const d=Math.hypot(Math.abs(x)-x0,(y-y0)*1.25)/r;return z>0&&d<1?mixc(f(x,y,z),c,k*(1-d*d)):f(x,y,z)};
export const DYE={line:{value:-1}};
export function dyed(m,k=1){const o=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{o.call(m,s,r);s.uniforms.DL=DYE.line;s.uniforms.DK={value:k};
    s.vertexShader='varying vec3 WP;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nWP=(modelMatrix*vec4(transformed,1.)).xyz;');
    s.fragmentShader='varying vec3 WP;uniform float DL,DK;\n'+s.fragmentShader.replace('#include <roughnessmap_fragment>',`{float w=1.-smoothstep(DL-.16,DL+.16,WP.y+.07*sin(WP.x*17.)+.05*sin(WP.x*31.+WP.z*23.));float l=dot(diffuseColor.rgb,vec3(.3,.55,.15));
      vec3 bl=mix(vec3(.003,.012,.15),vec3(.045,.20,.92),clamp(l*1.55,0.,1.));diffuseColor.rgb=mix(diffuseColor.rgb,bl,w*DK);}
      #include <roughnessmap_fragment>`)};m.customProgramCacheKey=()=>'dye'+(o.toString().length);return m}
const dfur=(g,o)=>{const f=fur(g,o);f.children.forEach(c=>dyed(c.material));return f};
export const taper=(g,k=.8,p=1.4)=>{const a=g.attributes.position;g.computeBoundingBox();const{min,max}=g.boundingBox;for(let i=0;i<a.count;i++){const u=(a.getY(i)-min.y)/(max.y-min.y),f=1-k*Math.pow(u,p);a.setX(i,a.getX(i)*f);a.setZ(i,a.getZ(i)*(1-(1-f)*.5))}g.computeVertexNormals();return g};
function limb2(F,col,r,l1,l2,hand,hr=1.35){const s=new T.Group(),e=new T.Group();const G=(rad,l)=>F(new T.CapsuleGeometry(rad,l,8,20),{color:col,len:.045,n:9,freq:46});
  at(G(r,l1),0,-l1/2,0,s);at(e,0,-l1,0,s);at(G(r*.94,l2),0,-l2/2,0,e);const h=at(F(ell(r*hr,r*hr*.95,r*hr,26),{color:hand,len:.045,n:8,freq:34}),0,-l2-r*.5,0,e);
  s.userData={e,h};return s}
const brows=(head,x,y,z,col,r,l,k)=>[-1,1].map(s=>{const p=new T.Group(),m=std(col,{roughness:.9});if(k)dyed(m);const o=cap(m,r,l);o.rotation.z=Math.PI/2;o.rotation.y=-s*.28;p.add(o);at(p,s*x,y,z,head);return p});
const cheeks=(head,x,y,z,r,c=0xf58a86)=>[-1,1].map(s=>{const m=ball(std(c,{roughness:1,transparent:true,opacity:.42}),r,r*.72,r*.3);m.castShadow=false;at(m,s*x,y,z,head);m.rotation.y=s*.55;return m});
const nose=(c,a,b,d)=>ball(std(c,{roughness:.16,clearcoat:1}),a,b,d);

export function jackal(){
  const g=new T.Group(),hip=new T.Group(),body=new T.Group();g.add(hip);hip.add(body);const A='#dd9a4e',CR='#ffecc9',DK='#5e3420',RD='#c9793a';
  at(dfur(ell(.40,.52,.36,44),{len:.075,n:14,freq:44,vc:(x,y,z)=>z>.13&&Math.abs(x)<.25&&y<.36?CR:A}),0,.74,0,body);
  const legs=[-1,1].map(s=>{const p=new T.Group();at(p,s*.21,.42,.02,g);at(dfur(ell(.155,.27,.17,20),{color:A,len:.05,n:8,freq:36}),0,-.08,0,p);at(dfur(ell(.165,.12,.27,22),{color:DK,len:.045,n:8,freq:36}),0,-.31,.09,p);return p});
  const arms=[-1,1].map(s=>at(limb2(dfur,A,.095,.24,.20,DK,1.42),s*.34,1.08,.06,body));
  // scarf
  const sm=dyed(std(0xe2452f,{roughness:.85,sheen:1,sheenColor:new T.Color(0xffb090)}),.62),sc=new T.Mesh(new T.TorusGeometry(.265,.095,14,36),sm);sc.rotation.x=Math.PI/2-.06;sc.castShadow=true;at(sc,0,1.20,.02,body);
  const fl=new T.Group();at(fl,.0,1.15,.30,body);const tg=new T.SphereGeometry(1,26,18);tg.scale(.24,.23,.05);{const a=tg.attributes.position;for(let i=0;i<a.count;i++){const u=(.23-a.getY(i))/.46;a.setX(i,a.getX(i)*(1.12-.95*u))}tg.computeVertexNormals()}const tm=new T.Mesh(tg,sm);tm.position.set(0,-.13,.055);tm.rotation.x=-.16;tm.castShadow=true;fl.add(tm);
  for(const[x,y]of[[-.10,-.04],[.10,-.04],[0,-.10],[0,-.20]]){const d=ball(std(0xffd65a,{roughness:.7}),.026,.026,.014);d.position.set(x,y,.105);fl.add(d)}
  const head=new T.Group();at(head,0,1.60,.04,body);
  head.add(dfur(ell(.60,.51,.49,64),{len:.07,n:17,freq:50,vc:blush((x,y,z)=>{const f=Math.abs(x);return y<-.10+f*.32&&z>-.05?CR:(f<.085&&z>.1&&y>.16?RD:A)},.41,-.13,.15,'#ff7d6e',.75)}));
  for(const s of[-1,1]){const c=dfur(taper(ell(.17,.26,.16,24),.75,1.2),{color:CR,len:.10,n:11,freq:24});at(c,s*.47,-.18,.04,head);c.scale.set(.95,.72,.95);c.rotation.z=-s*2.05;c.rotation.y=0}
  const sn=new T.Group();at(sn,0,-.13,.42,head);at(dfur(ell(.235,.165,.27,36),{len:.04,n:11,freq:54,vc:(x,y,z)=>y>.075&&Math.abs(x)<.13?A:CR}),0,0,.05,sn);
  const jaw=new T.Group();at(jaw,0,-.12,.0,sn);at(dfur(ell(.17,.085,.19,24),{color:CR,len:.035,n:9,freq:54}),0,-.035,.10,jaw);
  at(nose(0x2c1a1c,.095,.070,.065),0,.085,.335,sn);
  const mo=mouth(.115);at(mo,0,-.105,.262,sn);mo.rotation.x=.10;
  const eyes=[-1,1].map(s=>{const e=eye(.172,0x4f9a34,0xc8843f);dyed(e.children[4].children[0].material);at(e,s*.225,.085,.405,head);e.rotation.y=s*.16;return e});
  const brow=brows(head,.235,.345,.425,0x5a3018,.026,.12,1);
  const ears=[-1,1].map(s=>{const p=new T.Group();at(p,s*.36,.34,-.02,head);const a=dfur(taper(ell(.225,.36,.10,34),.86,1.25),{len:.055,n:12,freq:48,vc:(x,y,z)=>y>.20?DK:A});at(a,0,.27,0,p);const q=dyed(std(0xf2b79a,{roughness:.9}));const i=new T.Mesh(taper(ell(.145,.27,.05,24),.86,1.25),q);at(i,0,.22,.085,p);p.rotation.z=-s*.30;p.userData={q:p};return p});
  const tail=new T.Group();at(tail,0,.50,-.28,body);const seg=[];let par=tail;const R=[.12,.17,.215,.215,.17];R.forEach((r,i)=>{const s=new T.Group();s.position.y=i?.20:0;at(dfur(i==4?taper(ell(r,.25,r,22),.7,1.3):ell(r,.19,r,22),{color:i==4?DK:i==3?RD:A,len:.10,n:13,freq:32}),0,.12,0,s);par.add(s);seg.push(s);par=s});
  // marigold crown, hidden until he is king
  const cr=new T.Group();at(cr,0,.51,.03,head);const mg=[0xff7a00,0xffb400,0xe6380e].map(c=>std(c,{roughness:.75}));const N=15;for(let i=0;i<N;i++){const a=i/N*6.283,f=new T.Group();for(let j=0;j<9;j++){const b=j*2.4,q=.022*Math.sqrt(j)*1.35;const o=new T.Mesh(PET,mg[i%3]);o.position.set(q*Math.cos(b),.03-.005*j,q*Math.sin(b));o.rotation.set(0,-b,.35);o.castShadow=true;f.add(o)}f.position.set(Math.sin(a)*.40,.055*Math.sin(i*2.1),Math.cos(a)*.37);f.rotation.set(Math.cos(a)*1.1,0,-Math.sin(a)*1.1);f.scale.setScalar(1.12);cr.add(f);
    const lf=ball(std(0x3f9a2c,{roughness:.6}),.03,.012,.085);lf.position.set(Math.sin(a+.24)*.43,-.03,Math.cos(a+.24)*.40);lf.scale.setScalar(1.15);lf.rotation.y=a+.9;cr.add(lf)}cr.rotation.x=-.12;
  g.userData={hip,body,head,arms,legs,eyes,brow,mo,jaw,ears,seg,tail,cr,sn,scarf:fl,r:{ey:.345,smile:1}};return g;
}
const PET=ell(.050,.026,.034,10);
export function champa(){
  const g=new T.Group(),hip=new T.Group(),body=new T.Group();g.add(hip);hip.add(body);const A='#b3a4cf',L='#d9cde8',P='#f3a9bd';const o0={len:.03,n:7,freq:44};
  at(fur(ell(.76,.84,.70,44),{...o0,vc:(x,y,z)=>z>.30&&Math.abs(x)<.44&&y<.46?L:A}),0,1.02,0,body);
  const legs=[-1,1].map(s=>{const p=new T.Group();at(p,s*.38,.52,.04,g);at(fur(new T.CapsuleGeometry(.27,.18,8,24),{color:A,...o0}),0,-.12,0,p);at(fur(ell(.31,.17,.33,26),{color:A,...o0}),0,-.34,.05,p);for(let i=-1;i<2;i++)at(ball(std(0xfff0e6,{roughness:.4}),.07,.06,.04),i*.15,-.38,.345-.05*i*i,p);return p});
  const arms=[-1,1].map(s=>at(limb2((q,o)=>fur(q,{...o,...o0}),A,.17,.30,.26,A,1.18),s*.64,1.52,.06,body));
  const head=new T.Group();at(head,0,2.22,.08,body);head.add(fur(ell(.76,.70,.66,60),{...o0,vc:blush(()=>A,.50,-.17,.17,'#ff8fa8',.8)}));
  at(fur(ell(.40,.22,.34,28),{...o0,color:A}),0,.50,-.02,head);
  at(fur(ell(.44,.26,.30,30),{...o0,color:L}),0,-.42,.34,head);
  const hairs=new T.Group();at(hairs,0,.68,.10,head);for(let i=0;i<7;i++){const h=cap(std(0x6d5a92,{roughness:.8}),.016,.15);const a=(i-3)*.22;h.position.set(a*.35,.06,0);h.rotation.set(.15*Math.sin(i*3),0,-a);hairs.add(h)}
  const trunk=new T.Group();at(trunk,0,-.06,.56,head);const tr=[];let par=trunk;for(let i=0;i<10;i++){const s=new T.Group(),r=.205-.0115*i;s.position.y=i?-.115:0;at(fur(ell(r,.125,r,22),{color:A,len:.02,n:5,freq:46}),0,-.03,0,s);if(i==9)at(ball(std(P,{roughness:.7}),.065,.03,.065),0,-.135,0,s);par.add(s);tr.push(s);par=s}
  const ears=[-1,1].map(s=>{const p=new T.Group();at(p,s*.62,.12,-.08,head);const q=ell(.50,.58,.075,40),a=q.attributes.position;for(let i=0;i<a.count;i++){const y=a.getY(i)/.58;a.setX(i,a.getX(i)*(1+.16*y));a.setZ(i,a.getZ(i)+.10*Math.pow(a.getX(i)/.5,2))}q.computeVertexNormals();at(fur(q,{color:A,...o0}),s*.42,0,0,p);const k=ell(.37,.45,.04,34),b=k.attributes.position;for(let i=0;i<b.count;i++){const y=b.getY(i)/.45;b.setX(i,b.getX(i)*(1+.16*y));b.setZ(i,b.getZ(i)+.10*Math.pow(b.getX(i)/.5,2))}k.computeVertexNormals();at(fur(k,{color:P,len:.02,n:5,freq:46}),s*.44,0,.062,p);return p});
  const eyes=[-1,1].map(s=>{const e=eye(.205,0x7a4a24,0x9f8fbe);at(e,s*.335,.10,.50,head);e.rotation.y=s*.24;for(let i=0;i<3;i++){const l=cap(std(0x3a2850),.013,.085);l.position.set(s*(.10+.05*i),.20-.035*i,.13-.02*i);l.rotation.z=-s*(.55+.28*i);l.rotation.x=.5;e.add(l)}return e});
  const brow=brows(head,.33,.425,.55,0x6d5a92,.026,.14);
  const mo=mouth(.17);at(mo,0,-.44,.635,head);
  const fw=new T.Group();at(fw,-.50,.52,.34,head);for(let j=0;j<5;j++){const a=j*1.2566;const m=ball(std(0xfffdf4,{roughness:.55}),.068,.105,.025);m.position.set(.10*Math.sin(a),.10*Math.cos(a),0);m.rotation.z=-a;fw.add(m);const n=ball(std(0xffd23a,{roughness:.6}),.035,.055,.026);n.position.set(.052*Math.sin(a),.052*Math.cos(a),.008);n.rotation.z=-a;fw.add(n)}fw.rotation.set(-.35,-.5,.2);fw.scale.setScalar(1.25);
  // bead necklace
  for(let i=0;i<17;i++){const a=(i/16-.5)*2.5;const b=ball(std([0xff8f1f,0x22b2a6,0xffd23a][i%3],{roughness:.25,clearcoat:.8}),.060,.060,.060);at(b,.60*Math.sin(a),1.62-.20*Math.cos(a),.12+.56*Math.cos(a),body)}
  g.userData={hip,body,head,arms,legs,eyes,brow,mo,ears,tr,r:{ey:.425,smile:1}};return g;
}
export function bholu(){
  const g=new T.Group(),hip=new T.Group(),body=new T.Group();g.add(hip);hip.add(body);const A='#5b3322',CR='#f6dcae',B='#7a4830';
  at(fur(ell(.86,.94,.76,44),{len:.13,n:15,freq:27,droop:.55,vc:(x,y,z)=>{const v=Math.abs(y-(.02+Math.abs(x)*1.05));return z>.25&&v<.11&&Math.abs(x)<.44?CR:A}}),0,1.10,0,body);
  const legs=[-1,1].map(s=>{const p=new T.Group();at(p,s*.42,.50,.06,g);at(fur(ell(.31,.36,.32,24),{color:A,len:.09,n:9,freq:24}),0,-.05,0,p);at(fur(ell(.29,.18,.40,26),{color:B,len:.06,n:8,freq:30}),0,-.32,.13,p);return p});
  const arms=[-1,1].map(s=>at(limb2((q,o)=>fur(q,{...o,len:.08,n:9,freq:26}),A,.19,.36,.30,B,1.22),s*.74,1.66,.06,body));
  const head=new T.Group();at(head,0,2.42,.10,body);head.add(fur(ell(.80,.70,.66,60),{len:.09,n:17,freq:38,vc:blush(()=>A,.54,-.13,.17,'#c8564a',.6)}));
  for(const s of[-1,1]){at(fur(ell(.24,.24,.14,24),{color:A,len:.08,n:10,freq:26}),s*.60,.55,-.04,head);at(fur(ell(.14,.14,.05,18),{color:'#c98a62',len:.03,n:6,freq:40}),s*.60,.55,.10,head);at(fur(ell(.26,.20,.2,22),{color:A,len:.12,n:10,freq:20}),s*.60,-.28,.08,head)}
  at(fur(ell(.40,.29,.34,38),{color:CR,len:.045,n:11,freq:48}),0,-.19,.50,head);
  const jaw=new T.Group();at(jaw,0,-.36,.42,head);at(fur(ell(.27,.13,.24,28),{color:CR,len:.045,n:9,freq:48}),0,-.04,.10,jaw);
  at(nose(0x2a1a1a,.15,.105,.09),0,-.03,.83,head);
  const mo=mouth(.165);at(mo,0,-.345,.775,head);mo.rotation.x=.1;
  const eyes=[-1,1].map(s=>{const e=eye(.178,0x9a5a1c,0x7a4a30);at(e,s*.275,.145,.545,head);e.rotation.y=s*.18;return e});
  const brow=brows(head,.29,.40,.60,0x2f1810,.045,.15);
  // green check scarf
  const cv=document.createElement('canvas');cv.width=cv.height=64;const c=cv.getContext('2d');c.fillStyle='#2f9e58';c.fillRect(0,0,64,64);c.fillStyle='rgba(255,246,214,.85)';c.fillRect(0,8,64,7);c.fillRect(8,0,7,64);c.fillStyle='rgba(12,74,40,.55)';c.fillRect(0,36,64,14);c.fillRect(36,0,14,64);
  const tx=new T.CanvasTexture(cv);tx.wrapS=tx.wrapT=T.RepeatWrapping;tx.repeat.set(14,3);tx.colorSpace=T.SRGBColorSpace;const sm=std(0xffffff,{map:tx,roughness:.9});const sc=new T.Mesh(new T.TorusGeometry(.55,.14,16,48),sm);sc.rotation.x=Math.PI/2-.08;sc.castShadow=true;at(sc,0,1.86,.04,body);
  const t2=tx.clone();t2.repeat.set(2,3);t2.needsUpdate=true;const fl=new T.Group();at(fl,.34,1.80,.56,body);const m2=std(0xffffff,{map:t2,roughness:.9});for(const[x,r]of[[-.05,.12],[.08,-.25]]){const m=ball(m2,.10,.25,.035);m.position.set(x,-.22,0);m.rotation.z=r;fl.add(m)}fl.add(ball(m2,.10,.09,.08));
  g.userData={hip,body,head,arms,legs,eyes,brow,mo,jaw,scarf:fl,r:{ey:.40,smile:1}};return g;
}
export function honey(){const g=new T.Group(),m=std(0xb9552b,{roughness:.6});const pts=[[0,-.26],[.16,-.26],[.27,-.12],[.285,.02],[.20,.16],[.17,.20],[.215,.25],[.18,.25],[.14,.20]].map(p=>new T.Vector2(...p));const p=new T.Mesh(new T.LatheGeometry(pts,32),m);p.castShadow=true;m.side=T.DoubleSide;g.add(p);const h=std(0xffa81c,{roughness:.08,clearcoat:1,emissive:0x8a4300,emissiveIntensity:.35});at(ball(h,.17,.045,.17),0,.23,0,g);for(const[a,l]of[[.2,.16],[.9,.09],[-.6,.11],[2.4,.12],[3.6,.15]]){const d=cap(h,.035,l);d.position.set(.215*Math.sin(a),.20-l/2,.215*Math.cos(a));g.add(d)}
  for(let i=0;i<12;i++){const a=i/12*6.283;at(ball(std(0xfff0cf),.022,.022,.012),.285*Math.sin(a),-.03,.285*Math.cos(a),g)}return g}
export function ped(){ // storyteller tree
  const g=new T.Group(),body=new T.Group();g.add(body);const pr=[[1.75,0],[1.32,.18],[1.08,.55],[.98,1.1],[.96,1.8],[.98,2.5],[1.06,3.1],[1.25,3.7],[1.5,4.2]].map(p=>new T.Vector2(...p));const c=new T.SplineCurve(pr).getPoints(46);const q=new T.LatheGeometry(c,120),a=q.attributes.position,col=new Float32Array(a.count*3),k=new T.Color();
  for(let i=0;i<a.count;i++){const x=a.getX(i),y=a.getY(i),z=a.getZ(i),r=Math.hypot(x,z),th=Math.atan2(x,z),face=Math.exp(-(th*th)/.30-Math.pow((y-1.95)/.9,2));const w=Math.sin(th*17+1.3*Math.sin(y*1.7)+.6*Math.sin(y*4+th*3)),ro=(y<.7?.34*(1-y/.7)*Math.pow(Math.max(0,Math.cos(th*3.5)),2):0);const n=r+(.045*w)*(1-.85*face)+ro;a.setX(i,x/r*n);a.setZ(i,z/r*n);k.setHSL(.065+.008*w,.60,.155+.04*w*(1-.7*face)+.035*face);col.set([k.r,k.g,k.b],i*3)}
  q.setAttribute('color',new T.BufferAttribute(col,3));q.computeVertexNormals();const tr=new T.Mesh(q,std(0xffffff,{vertexColors:true,roughness:.92,envMapIntensity:.5}));tr.castShadow=tr.receiveShadow=true;body.add(tr);
  const head=new T.Group();at(head,0,2.05,.80,body);const bk='#8a5230';
  const eyes=[-1,1].map(s=>{const e=eye(.27,0x5c3a18,0x9a5f38);at(e,s*.36,.22,.10,head);e.rotation.y=s*.16;return e});
  const lm=std(0x4fae35,{roughness:.6});const brow=[-1,1].map(s=>{const p=new T.Group();for(const[x,r]of[[-.10,.25],[.10,-.25]]){const o=ball(lm,.19,.075,.05);o.position.set(x,0,0);o.rotation.z=r;p.add(o)}at(p,s*.38,.62,.24,head);p.rotation.y=s*.25;return p});
  const ns=ball(std(0x935530,{roughness:.8}),.17,.20,.19);at(ns,0,-.09,.27,head);cheeks(head,.60,-.16,.10,.17,0xff7a5c);
  const mo=mouth(.27);at(mo,0,-.44,.23,head);
  for(const s of[-1,1]){const m=new T.Group();for(let j=0;j<3;j++){const o=ball(lm,.17-.03*j,.055,.04);o.position.set(s*(.13+.13*j),-.02-.035*j+.02*j*j,0);o.rotation.z=-s*.28;m.add(o)}at(m,0,-.285,.33,head);}
  const arms=[-1,1].map(s=>{const p=new T.Group();at(p,s*.95,2.35,.1,body);const mk=(r1,r2,l)=>{const m=new T.Mesh(new T.CylinderGeometry(r2,r1,l,12),std(0x7c4829,{roughness:.9}));m.castShadow=true;m.position.y=l/2;return m};p.add(mk(.17,.12,.85));const e=new T.Group();e.position.y=.82;p.add(e);e.add(mk(.12,.07,.6));for(const r of[-.6,0,.6]){const f=new T.Group();f.position.y=.56;f.rotation.z=r;f.add(mk(.05,.03,.24));const l=ball(lm,.10,.17,.03);l.position.y=.36;f.add(l);e.add(f)}p.userData={e};return p});
  const crown=new T.Group();at(crown,0,4.2,0,body);const bs=[];for(let i=0;i<17;i++){const an=i*2.39996,R=i<5?.8:2.0+.5*rnd();bs.push([R*Math.cos(an)*1.35,.65+(i%4)*.55-(R>1?.25:0),R*Math.sin(an)*.85,1.05+.35*rnd()])}bs.push([-1.1,.15,1.25,.75],[1.15,.15,1.25,.75],[0,.35,1.45,.75]);const fo=foliage(bs,300,.34,.28,.27);fo.traverse(o=>{if(o.material){o.material.roughness=1;o.material.envMapIntensity=.15}});crown.add(fo);
  g.userData={body,head,arms,eyes,brow,mo,crown,r:{ey:.62,smile:1}};return g;
}
