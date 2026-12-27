import * as T from 'three';
import {RoomEnvironment} from '/node_modules/three/examples/jsm/environments/RoomEnvironment.js';
export {T};
export const rnd=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(77);
const V=(x,y,z)=>new T.Vector3(x,y,z);
export function stage(w,h){
  const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(w,h);document.body.appendChild(r.domElement);
  r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1.08;
  const s=new T.Scene();s.environment=new T.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture;s.environmentIntensity=.36;
  s.fog=new T.Fog(0xcfe9ee,16,60);
  const sky=new T.Mesh(new T.SphereGeometry(90,32,16),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 p;void main(){float h=clamp(p.y/45.,0.,1.);gl_FragColor=vec4(mix(vec3(.80,.93,.96),vec3(.16,.50,.90),pow(h,.7)),1.);}'}));s.add(sky);
  s.add(new T.HemisphereLight(0xcfe8ff,0x8fae5a,.95));
  const k=new T.DirectionalLight(0xffe2b0,3.3);k.position.set(-6,10,8);k.castShadow=true;k.shadow.mapSize.set(1536,1536);Object.assign(k.shadow.camera,{left:-9,right:9,top:9,bottom:-6,near:1,far:32});k.shadow.radius=5;k.shadow.bias=-.0006;k.shadow.normalBias=.04;s.add(k);
  const rim=new T.DirectionalLight(0xfff0d0,2.2);rim.position.set(7,6,-9);s.add(rim);
  return{r,s,key:k};
}
export const std=(c,o={})=>new T.MeshPhysicalMaterial({color:c,roughness:.55,...o});
// fur = instanced shells over any geometry; strands live in object space
export function fur(geo,{color=0xffffff,tip=null,len=.09,n=11,freq=26,droop=.25,dir=null,vc=null}){
  const g=new T.Group();
  if(vc){const p=geo.attributes.position,a=new Float32Array(p.count*3),c=new T.Color();for(let i=0;i<p.count;i++){c.set(vc(p.getX(i),p.getY(i),p.getZ(i)));a.set([c.r,c.g,c.b],i*3)}geo.setAttribute('color',new T.BufferAttribute(a,3));color=0xffffff}
  const base=new T.Mesh(geo,new T.MeshStandardMaterial({color,roughness:.9,vertexColors:!!vc}));base.castShadow=base.receiveShadow=true;g.add(base);
  const m=new T.MeshStandardMaterial({color,roughness:.8,vertexColors:!!vc,envMapIntensity:.9});
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,{L:{value:len},N:{value:n},F:{value:freq},D:{value:droop}});
    s.vertexShader='uniform float L,N,D;varying float H;varying vec3 B;\n'+s.vertexShader.replace('#include <begin_vertex>',`H=(float(gl_InstanceID)+1.)/N;B=position;vec3 nn=normalize(normal);vec3 transformed=position+nn*L*H+vec3(${dir?dir.join(','):'0.,-1.,0.'})*L*D*H*H;`);
    s.fragmentShader='uniform float F;varying float H;varying vec3 B;float h3(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}\n'+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
      vec3 q=B*F;q+=.6*sin(q.yzx*.55)+.25*sin(q.zxy*1.3);vec3 ce=floor(q);float rr=h3(ce);vec3 lo=fract(q)-.5-.42*(vec3(h3(ce+3.7),h3(ce+9.1),h3(ce+5.3))-.5);float ln=.35+.65*rr;if(H>ln||length(lo)>mix(.80,.16,H/ln))discard;
      diffuseColor.rgb*=mix(.50,1.16,pow(H,.65))*(.90+.2*rr);`)};
  const sh=new T.InstancedMesh(geo,m,n);const I=new T.Matrix4();for(let i=0;i<n;i++)sh.setMatrixAt(i,I);sh.receiveShadow=true;sh.frustumCulled=false;g.add(sh);return g;
}
export const ell=(a,b,c,seg=40)=>{const g=new T.SphereGeometry(1,seg,Math.round(seg*.7));g.scale(a,b,c);g.computeVertexNormals();return g};
export const at=(o,x,y,z,p)=>{o.position.set(x,y,z);p&&p.add(o);return o};
export const ball=(m,a,b,c)=>{const o=new T.Mesh(ell(a,b,c,28),m);o.castShadow=o.receiveShadow=true;return o};
export const cap=(m,r,l)=>{const o=new T.Mesh(new T.CapsuleGeometry(r,l,8,20),m);o.castShadow=true;return o};
export function eye(r,iris,skin){
  const g=new T.Group();g.scale.set(1,1.08,.84);g.add(ball(std(0xffffff,{roughness:.12,envMapIntensity:.6}),r,r,r));
  const look=new T.Group();g.add(look);
  const d=(k,rad,z)=>{const m=new T.Mesh(new T.SphereGeometry(r*z,40,22,0,Math.PI*2,0,rad),new T.MeshPhysicalMaterial({color:k,roughness:.06,clearcoat:1}));m.rotation.x=Math.PI/2;look.add(m)};
  d(0x2a1408,.86,1.012);d(iris,.77,1.02);d(0x080506,.50,1.03);
  const hl=(x,y,s)=>{const m=new T.Mesh(new T.SphereGeometry(r*s,14,10),new T.MeshBasicMaterial({color:0xffffff,toneMapped:false}));m.position.set(x*r,y*r,r*Math.sqrt(1-x*x-y*y)*1.03);m.scale.z=.4;g.add(m)};hl(-.26,.36,.17);hl(.22,-.24,.08);
  const lid=new T.Group();const lm=std(skin,{roughness:.85});const L=new T.Mesh(new T.SphereGeometry(r*1.09,30,14,0,Math.PI*2,0,Math.PI/2),lm);lid.add(L);g.add(lid);
  g.userData={look,set(b,lx=0,ly=0,mood=0){lid.rotation.x=T.MathUtils.lerp(-.95+mood*.35,.62,b);look.rotation.set(-ly*.4,lx*.45,0)}};g.userData.set(0);return g;
}
export function mouth(w){ // open 0..1, smile
  const g=new T.Group(),dark=ball(std(0x4a0f14,{roughness:.6}),w,w*.8,.10),t=ball(std(0xe8686c,{roughness:.35}),w*.62,w*.34,.09);t.position.set(0,-w*.38,.045);g.add(dark,t);
  const c=new T.QuadraticBezierCurve3(V(-w*1.15,w*.22,0),V(0,-w*.62,.07),V(w*1.15,w*.22,0));const line=new T.Mesh(new T.TubeGeometry(c,24,.017,8),std(0x4a1c12));g.add(line);
  g.userData={dark,t,set(o,sm=1){dark.visible=t.visible=o>.06;dark.scale.set(.75+.35*o,Math.max(.12,o),1);t.scale.set(.8+.3*o,Math.max(.1,o),1);t.position.y=-w*.42*o;line.scale.y=sm;line.visible=o<.10}};g.userData.set(0);return g;
}
export function limb(col,r,l1,l2,hand,furry=true){ // shoulder pivot, elbow pivot
  const s=new T.Group(),e=new T.Group();const F=(rad,l)=>{const g=new T.CapsuleGeometry(rad,l,8,20);return furry?fur(g,{color:col,len:.05,n:8,freq:34}):cap(std(col),rad,l)};
  const a=F(r,l1);a.position.y=-l1/2;s.add(a);e.position.y=-l1;s.add(e);const b=F(r*.92,l2);b.position.y=-l2/2;e.add(b);const h=fur(ell(r*1.35,r*1.25,r*1.35,26),{color:hand,len:.05,n:8,freq:32});h.position.y=-l2-r*.5;e.add(h);s.userData={e,h};return s;
}
export function lion(){
  const g=new T.Group(),body=new T.Group();g.add(body);
  const LY='#e9992f',CRM='#ffe0ad';
  const b=fur(ell(.80,1.0,.70),{len:.08,vc:(x,y,z)=>z>.30&&Math.abs(x)<.48&&y<.62?CRM:LY});at(b,0,1.18,0,body);
  const legs=[-1,1].map(s=>{const l=limb(LY,.27,.34,.24,CRM);at(l,s*.42,.80,.06,g);const f=fur(ell(.33,.21,.45,28),{color:CRM,len:.05,n:8,freq:32});at(f,0,-.24,.16,l.userData.e);l.userData.h.visible=false;return l});
  const arms=[-1,1].map(s=>at(limb(LY,.20,.48,.42,CRM),s*.70,1.80,.05,body));
  const head=new T.Group();at(head,0,2.62,.10,body);
  const mane=new T.Group();head.add(mane);const mc=['#a8431a','#bd5320','#8f3614'];
  for(let k=0;k<2;k++)for(let i=0;i<13;i++){const a=i/13*Math.PI*2+k*.24,R=k?.98:.86;const o=fur(ell(.40,.46,.36,22),{color:mc[(i+k)%3],len:.27,n:13,freq:12,droop:.5});o.position.set(Math.sin(a)*R,Math.cos(a)*R*.98-.04,k?-.38:-.12);o.rotation.z=-a;mane.add(o)}
  head.add(fur(ell(.92,.86,.78,48),{len:.07,freq:30,vc:(x,y,z)=>LY}));
  for(const s of[-1,1]){const e=fur(ell(.25,.27,.15,24),{color:LY,len:.06,n:9});at(e,s*.72,.74,.12,head);at(fur(ell(.15,.17,.06,18),{color:'#f2b98a',len:.04,n:6}),s*.72,.72,.25,head)}
  for(const s of[-1,1])at(fur(ell(.31,.25,.26,30),{color:CRM,len:.045,n:9,freq:34}),s*.20,-.27,.70,head);
  at(fur(ell(.29,.17,.20,26),{color:CRM,len:.05,n:9}),0,-.53,.62,head);
  const nose=ball(std(0x5a2a22,{roughness:.22,clearcoat:.8}),.17,.115,.10);at(nose,0,-.10,.95,head);
  const eyes=[-1,1].map(s=>{const e=eye(.235,0x8a5a16,0xd98a28);at(e,s*.31,.13,.66,head);e.rotation.y=s*.13;return e});
  const brow=[-1,1].map(s=>{const o=fur(new T.CapsuleGeometry(.055,.24,6,14),{color:'#7c2f12',len:.05,n:7});o.rotation.z=Math.PI/2;const p=new T.Group();p.add(o);at(p,s*.32,.47,.72,head);return p});
  const mo=mouth(.20);at(mo,0,-.44,.86,head);
  const cr=new T.Group(),gold=new T.MeshPhysicalMaterial({color:0xffc22e,metalness:.35,roughness:.25,envMapIntensity:1.6,emissive:0x5a3500,emissiveIntensity:.5});
  const ringG=new T.CylinderGeometry(.40,.36,.20,40,1,true);const ring=new T.Mesh(ringG,gold);gold.side=T.DoubleSide;cr.add(ring);
  for(let i=0;i<7;i++){const a=i/7*Math.PI*2;const c=new T.Mesh(new T.ConeGeometry(.115,.30,12),gold);c.position.set(Math.sin(a)*.385,.22,Math.cos(a)*.385);cr.add(c);const j=ball(std([0xe02a3c,0x1f8fe0,0x23b26a][i%3],{roughness:.1,clearcoat:1}),.05,.05,.04);j.position.set(Math.sin(a+.45)*.39,0,Math.cos(a+.45)*.39);cr.add(j);const k=ball(gold,.045,.045,.045);k.position.set(Math.sin(a)*.385,.38,Math.cos(a)*.385);cr.add(k)}
  cr.traverse(o=>o.castShadow=true);at(cr,.02,.98,.06,head);cr.rotation.z=-.06;
  const tail=new T.Group();at(tail,.35,.75,-.55,g);const seg=[];let par=tail;for(let i=0;i<6;i++){const s=new T.Group();s.position.y=i?.27:0;const m=cap(std(0xdd8a28,{roughness:.9}),.075,.22);m.position.y=.13;s.add(m);par.add(s);seg.push(s);par=s}at(fur(ell(.17,.25,.17,20),{color:'#a8431a',len:.16,n:12,freq:16}),0,.40,0,par);
  g.userData={body,head,arms,legs,eyes,brow,mo,seg,mane};return g;
}
export function hare(){
  const g=new T.Group(),body=new T.Group();g.add(body);const W='#f4f1f6',G='#c9c3d6',P='#f6a9b2';
  at(fur(ell(.44,.56,.40,34),{len:.07,vc:(x,y,z)=>z>.16&&Math.abs(x)<.28&&y<.34?'#ffffff':G}),0,.74,0,body);
  at(fur(ell(.17,.17,.17,18),{color:'#ffffff',len:.10,n:10}),0,.52,-.44,body);
  const legs=[-1,1].map(s=>{const p=new T.Group();at(p,s*.24,.30,.05,g);at(fur(ell(.17,.26,.18,20),{color:G,len:.05,n:8}),0,0,0,p);at(fur(ell(.17,.12,.32,22),{color:W,len:.05,n:8}),0,-.20,.14,p);return p});
  const arms=[-1,1].map(s=>at(limb(G,.105,.24,.20,W),s*.38,1.06,.08,body));
  const sc=new T.Mesh(new T.TorusGeometry(.30,.105,14,36),std(0x1aa7a0,{roughness:.8,sheen:1}));sc.rotation.x=Math.PI/2;sc.castShadow=true;at(sc,0,1.19,.02,body);
  const kn=new T.Group();at(kn,.16,1.12,.34,body);kn.add(ball(std(0x1aa7a0,{roughness:.8}),.10,.09,.07));const fl=cap(std(0x138983,{roughness:.8}),.07,.20);fl.position.set(.04,-.19,.02);fl.rotation.z=.2;kn.add(fl);
  const head=new T.Group();at(head,0,1.68,.05,body);head.add(fur(ell(.56,.51,.49,44),{len:.06,freq:34,vc:(x,y,z)=>y<-.12&&z>.05?'#ffffff':G}));
  for(const s of[-1,1]){at(fur(ell(.17,.14,.14,22),{color:'#ffffff',len:.035,n:7,freq:38}),s*.105,-.17,.42,head);at(ball(std(0xf59aa4,{roughness:.9,transparent:true,opacity:.55}),.10,.07,.03),s*.37,-.13,.385,head)}
  at(ball(std(0xef7f8c,{roughness:.25,clearcoat:.7}),.065,.05,.045),0,-.06,.56,head);
  const eyes=[-1,1].map(s=>{const e=eye(.165,0x3b7fc4,0xbdb6cc);at(e,s*.20,.075,.40,head);e.rotation.y=s*.16;return e});
  const brow=[-1,1].map(s=>{const p=new T.Group();const o=cap(std(0x8d84a3,{roughness:.9}),.022,.13);o.rotation.z=Math.PI/2;p.add(o);at(p,s*.21,.315,.44,head);return p});
  const mo=mouth(.105);at(mo,0,-.29,.475,head);const te=ball(std(0xffffff,{roughness:.2}),.045,.055,.025);at(te,0,-.255,.545,head);
  const ears=[-1,1].map(s=>{const p=new T.Group();at(p,s*.22,.40,-.02,head);const q=new T.Group();at(fur(ell(.135,.40,.085,24),{color:G,len:.05,n:9}),0,.32,0,p);at(ball(std(P,{roughness:.8}),.08,.30,.04),0,.32,.10,p);at(q,0,.62,0,p);at(fur(ell(.115,.24,.075,20),{color:G,len:.05,n:9}),0,.12,0,q);at(ball(std(P,{roughness:.8}),.066,.18,.04),0,.09,.085,q);p.userData={q};return p});
  g.userData={body,head,arms,legs,eyes,brow,mo,ears};return g;
}
const LG=new T.BufferGeometry();LG.setAttribute('position',new T.BufferAttribute(new Float32Array([0,0,0,-.5,.45,.12,.5,.45,.12,0,1.1,.30]),3));LG.setIndex([0,2,1,1,2,3]);LG.setAttribute('normal',new T.BufferAttribute(new Float32Array([0,.3,1,0,.3,1,0,.3,1,0,.3,1]),3));
export function foliage(blobs,per,size,hue,light=.27){
  const g=new T.Group(),N=blobs.length*per,m=new T.MeshStandardMaterial({roughness:.7,side:T.DoubleSide,envMapIntensity:.35}),I=new T.InstancedMesh(LG,m,N),M=new T.Matrix4(),q=new T.Quaternion(),tw=new T.Quaternion(),c=new T.Color(),Z=V(0,0,1);let k=0;
  m.onBeforeCompile=x=>{x.vertexShader=x.vertexShader.replace('#include <beginnormal_vertex>','vec3 objectNormal=vec3(0.,.25,1.);')};
  for(const[x,y,z,r]of blobs){const b=ball(std(new T.Color().setHSL(hue,.6,light*.55),{roughness:1,envMapIntensity:.2}),r*.80,r*.76,r*.80);b.position.set(x,y,z);g.add(b);
    for(let i=0;i<per;i++){const u=1-2*(i+.5)/per,a=i*2.39996+rnd()*.3,h=Math.sqrt(1-u*u),n=V(h*Math.cos(a),u,h*Math.sin(a));q.setFromUnitVectors(Z,n.clone().add(V(0,-.7,0)).normalize());tw.setFromAxisAngle(Z,rnd()*6.3);q.multiply(tw);const w=size*(.75+rnd()*.5);M.compose(V(x+n.x*r*.93,y+n.y*r*.88,z+n.z*r*.93),q,V(w,w,w));I.setMatrixAt(k,M);c.setHSL(hue+rnd()*.035,.62,light*(.70+.42*(n.y*.5+.5)+rnd()*.28));I.setColorAt(k++,c)}}
  I.castShadow=I.receiveShadow=true;I.frustumCulled=false;g.add(I);return g}
export function meadow(s){
  const gg=new T.PlaneGeometry(90,70,120,90);gg.rotateX(-Math.PI/2);const p=gg.attributes.position,H=(x,z)=>.10*Math.sin(x*.5)*Math.cos(z*.4)+(z<-9?Math.min(1,(-9-z)/14)*(2.2+1.5*Math.sin(x*.13+1)+.8*Math.sin(x*.31)):0)-(Math.hypot(x,z)<6?.10*Math.sin(x*.5)*Math.cos(z*.4):0);
  for(let i=0;i<p.count;i++)p.setY(i,H(p.getX(i),p.getZ(i)));gg.computeVertexNormals();const gr=new T.Mesh(gg,std(0x3f8a1c,{roughness:1,envMapIntensity:.3}));gr.receiveShadow=true;s.add(gr);
  const bl=new T.BufferGeometry();bl.setAttribute('position',new T.BufferAttribute(new Float32Array([-.022,0,0,.022,0,0,-.012,.13,.02,.012,.13,.02,0,.25,.06]),3));bl.setIndex([0,1,2,1,3,2,2,3,4]);bl.setAttribute('normal',new T.BufferAttribute(new Float32Array([0,1,.2,0,1,.2,0,1,.2,0,1,.2,0,1,.2]),3));
  const N=26000,gm=new T.MeshStandardMaterial({roughness:1,side:T.DoubleSide,envMapIntensity:.25}),I=new T.InstancedMesh(bl,gm,N),M=new T.Matrix4(),q=new T.Quaternion(),c=new T.Color();const U={t:{value:0}};
  gm.onBeforeCompile=k=>{k.uniforms.tt=U.t;k.vertexShader='uniform float tt;\n'+k.vertexShader.replace('#include <begin_vertex>','vec3 transformed=position;float w=position.y*position.y*5.;transformed.x+=w*.35*sin(tt*1.7+instanceMatrix[3][0]*.8+instanceMatrix[3][2]*.5);')};
  for(let i=0;i<N;i++){const r=Math.pow(rnd(),.75),z=6-r*20,x=(rnd()-.5)*(10+(6-z)*1.5);q.setFromEuler(new T.Euler((rnd()-.5)*.5,rnd()*6.3,(rnd()-.5)*.5));const k=.7+rnd()*.75;M.compose(V(x,H(x,z),z),q,V(k*1.3,k,k));I.setMatrixAt(i,M);c.setHSL(.255+rnd()*.05,.74,.17+rnd()*.13);I.setColorAt(i,c)}I.receiveShadow=true;I.frustumCulled=false;s.add(I);
  for(let i=0;i<70;i++){const x=(rnd()-.5)*20,z=4.2-rnd()*12;if(Math.hypot(x,z)<1.2)continue;const f=new T.Group(),k=[0xffffff,0xffd23c,0xff6d8f,0xb07cff][i%4];for(let j=0;j<5;j++){const a=j*1.257;const m=ball(std(k,{roughness:.6}),.055,.022,.055);m.position.set(.062*Math.cos(a),0,.062*Math.sin(a));f.add(m)}const m=ball(std(0xffa31a),.04,.035,.04);f.add(m);f.position.set(x,H(x,z)+.24,z);f.rotation.x=.5;s.add(f)}
  const tree=(x,z,k,hue)=>{const t=new T.Group();const tr=new T.Mesh(new T.CylinderGeometry(.26,.46,3,14,6),std(0x7b4a26,{roughness:.95}));tr.position.y=1.5;tr.castShadow=true;t.add(tr);const bs=[];for(let i=0;i<9;i++){const a=i*2.4,r=i?1.15:0;bs.push([r*Math.cos(a),3.5+(i%3)*.62,r*Math.sin(a)*.8,1.0+.3*rnd()])}t.add(foliage(bs,z<-8?190:380,z<-8?.36:.27,hue,.30));t.position.set(x,H(x,z),z);t.scale.setScalar(k);s.add(t);return t};
  const trees=[tree(-6.4,-3.6,1.35,.26),tree(6.8,-4.2,1.45,.29),tree(-3.2,-10,1.1,.28),tree(3.4,-11,1.2,.25),tree(-10,-11,1.5,.30),tree(10.5,-12,1.4,.27),tree(0,-17,1.2,.29)];
  for(const[x,z,k]of[[-3.9,-3.4,.7],[4.4,-3,.8],[-5.6,.4,.6],[5.9,.2,.55]]){const o=foliage([[0,0,0,.9],[.7,-.1,.1,.65],[-.7,-.12,.1,.62]],300,.19,.30,.25);o.position.set(x,.35*k,z);o.scale.setScalar(k);s.add(o)}
  const cm=new T.MeshStandardMaterial({color:0xffffff,roughness:1,emissive:0xbcd6ea,emissiveIntensity:.35,fog:false});const cl=[];for(const[x,y,z,k]of[[-15,15,-42,2.4],[9,18,-45,3],[24,13,-42,2.1],[-30,20,-46,2.8]]){const g=new T.Group();for(let i=0;i<7;i++){const m=new T.Mesh(ell(1.1+rnd()*.7,.8+rnd()*.5,.9,20),cm);m.position.set((i-3)*.95,.35*Math.sin(i*1.9)+(i==3?.6:0),rnd());g.add(m)}g.position.set(x,y,z);g.scale.setScalar(k);s.add(g);cl.push(g)}
  return{U,trees,cl,H};
}
