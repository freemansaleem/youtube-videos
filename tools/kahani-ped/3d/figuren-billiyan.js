// Characters and props of "Do Billiyan aur Bandar": cheeni() white cat, mirchi() ginger tabby, matku() monkey, roti pieces, scale, laddus
import {T,fur,ell,at,ball,cap,eye,mouth,std} from '/kit.js';
import {taper} from '/figuren-neela-siyar.js';
const V=(x,y,z)=>new T.Vector3(x,y,z),{sin,cos,abs,min,max,PI,hypot}=Math;
const C3=c=>new T.Color(c),sm=(a,b,x)=>{x=max(0,min(1,(x-a)/(b-a)));return x*x*(3-2*x)};
const mixc=(a,b,t)=>C3(a).lerp(C3(b),max(0,min(1,t)));
const blush=(f,x0,y0,r,c,k)=>(x,y,z)=>{const d=hypot(abs(x)-x0,(y-y0)*1.25)/r;return z>0&&d<1?mixc(f(x,y,z),c,k*(1-d*d)):f(x,y,z)};
function limb(col,r,l1,l2,hand,hr=1.4,vc=null){const s=new T.Group(),e=new T.Group();const G=(rad,l,o)=>fur(new T.CapsuleGeometry(rad,l,8,20),{color:col,len:.05,n:9,freq:44,vc});
  at(G(r,l1),0,-l1/2,0,s);at(e,0,-l1,0,s);at(G(r*.95,l2),0,-l2/2,0,e);const h=at(fur(ell(r*hr,r*hr*.95,r*hr,26),{color:hand,len:.045,n:8,freq:34}),0,-l2-r*.5,0,e);s.userData={e,h};return s}
const brows=(head,x,y,z,col,r,l)=>[-1,1].map(s=>{const p=new T.Group(),o=cap(std(col,{roughness:.9}),r,l);o.rotation.z=PI/2;o.rotation.y=-s*.28;p.add(o);at(p,s*x,y,z,head);return p});
const lashes=(e,s,r,c)=>{for(let i=0;i<3;i++){const l=cap(std(c),.011,.07);l.position.set(s*(.60+.24*i)*r,(.98-.20*i)*r,(.62-.12*i)*r);l.rotation.z=-s*(.55+.30*i);l.rotation.x=.5;e.add(l)}};
function katze(o){
  const g=new T.Group(),hip=new T.Group(),body=new T.Group();g.add(hip);hip.add(body);
  at(fur(ell(.43,.53,.38,48),{len:o.fl||.075,n:14,freq:42,vc:o.bc}),0,.74,0,body);
  const legs=[-1,1].map(s=>{const p=new T.Group();at(p,s*.22,.42,.02,g);at(fur(ell(.165,.26,.18,20),{color:o.A,len:.05,n:8,freq:36}),0,-.08,0,p);at(fur(ell(.175,.12,.26,22),{color:o.paw,len:.045,n:8,freq:36}),0,-.31,.09,p);return p});
  const arms=[-1,1].map(s=>at(limb(o.A,.10,.24,.20,o.paw,1.40,o.ac),s*.35,1.07,.06,body));
  const head=new T.Group();at(head,0,1.60,.04,body);
  head.add(fur(ell(.67,.53,.50,84),{len:.072,n:17,freq:48,vc:blush(o.hc,.44,-.14,.16,o.bl||'#ff7d8a',.75)}));
  for(const s of[-1,1]){const c=fur(taper(ell(.16,.24,.15,24),.75,1.2),{color:o.tuft,len:.10,n:11,freq:24});at(c,s*.55,-.20,.02,head);c.scale.set(.95,.70,.95);c.rotation.z=-s*2.05;
    const c2=fur(taper(ell(.13,.20,.12,22),.75,1.2),{color:o.tuft,len:.09,n:10,freq:24});at(c2,s*.46,-.31,.04,head);c2.scale.set(.9,.62,.9);c2.rotation.z=-s*2.45}
  // three little locks between the ears
  const lock=new T.Group();at(lock,0,.50,.12,head);for(let i=-1;i<2;i++){const c=fur(taper(ell(.095,.13,.085,20),.55,1.6),{color:o.lock,len:.085,n:12,freq:26,droop:-.35});at(c,i*.085,.015-.02*abs(i),0,lock);c.rotation.z=-i*.62;c.rotation.x=.45}
  for(const s of[-1,1])at(fur(ell(.140,.105,.115,28),{color:o.muz,len:.035,n:10,freq:54}),s*.10,-.165,.445,head);
  const jaw=new T.Group();at(jaw,0,-.245,.36,head);at(fur(ell(.125,.075,.10,22),{color:o.muz,len:.032,n:8,freq:54}),0,-.01,.05,jaw);
  at(ball(std(o.nose,{roughness:.2,clearcoat:.8}),.062,.044,.04),0,-.092,.555,head);
  const mo=mouth(.105);at(mo,0,-.232,.545,head);mo.rotation.x=.08;
  for(const s of[-1,1])for(let i=0;i<3;i++){const w=cap(std(o.wh,{roughness:.4}),.0065,.36);w.castShadow=false;w.position.set(s*(.41+.02*i),-.135-.055*i,.47-.02*i);w.rotation.set(0,s*.42,s*(PI/2-.16+.17*i));head.add(w)}
  const eyes=[-1,1].map(s=>{const e=eye(.186,o.iris,o.lid);at(e,s*.250,.055,.418,head);e.rotation.y=s*.18;lashes(e,s,.186,o.lash);return e});
  const brow=brows(head,.255,.335,.43,o.brow,.022,.11);
  const ears=[-1,1].map(s=>{const p=new T.Group();at(p,s*.41,.36,-.02,head);at(fur(taper(ell(.255,.31,.11,34),.84,1.25),{len:.055,n:12,freq:48,vc:o.ec}),0,.22,0,p);const i=new T.Mesh(taper(ell(.165,.225,.05,24),.84,1.25),std(0xf7a8b4,{roughness:.9}));at(i,0,.18,.108,p);at(fur(taper(ell(.09,.12,.04,16),.8,1.2),{color:o.tuft,len:.06,n:8,freq:30}),-s*.06,.02,.12,p);return p});
  const tail=new T.Group();at(tail,0,.44,-.30,body);const seg=[];let par=tail;for(let i=0;i<8;i++){const s=new T.Group(),r=o.tr*(i==7?1.05:1+.05*i);s.position.y=i?.135:0;at(fur(i==7?taper(ell(r,.17,r,20),.5,1.6):ell(r,.125,r,20),{color:o.tc(i),len:o.tl,n:12,freq:34}),0,.07,0,s);par.add(s);seg.push(s);par=s}
  const sc=o.kragen(body);
  g.userData={hip,body,head,arms,legs,eyes,brow,mo,jaw,ears,seg,tail,scarf:sc,lock};return g}
export function cheeni(){const W='#fbf4ea',CR='#ffffff',K='#cf9258';
  return katze({fl:.09,A:W,paw:'#ffffff',tuft:'#ffffff',muz:'#ffffff',lock:K,nose:0xf07f92,wh:0xb9a898,iris:0x2f8fd0,lid:0xe6d3c2,lash:0x5a3a30,brow:0xa87850,tr:.115,tl:.12,bl:'#ff8a98',
    bc:(x,y,z)=>z>.12&&abs(x)<.26?CR:W,ac:null,hc:(x,y,z)=>{const d=hypot((x-.30)/.36,(y-.24)/.30);return z>-.2&&d<1?mixc(K,W,sm(.75,1,d)):W},ec:(x,y,z)=>mixc(W,K,sm(.0,.24,y)),tc:i=>i>5?K:W,
    kragen:b=>{const s=new T.Mesh(new T.TorusGeometry(.315,.066,14,40),std(0x12a5b5,{roughness:.55,sheen:1}));s.rotation.x=PI/2-.10;s.castShadow=true;at(s,0,1.12,.02,b);const p=new T.Group();at(p,0,1.05,.385,b);const g=std(0xffc02e,{metalness:.55,roughness:.22,envMapIntensity:1.6,emissive:0x5a3200,emissiveIntensity:.4});p.add(ball(g,.085,.085,.085));at(ball(std(0x5a3208),.05,.012,.02),0,-.035,.075,p);at(ball(std(0x5a3208),.018,.018,.014),0,-.035,.085,p);const r=new T.Mesh(new T.TorusGeometry(.086,.012,8,28),g);r.rotation.x=PI/2;p.add(r);return p}})}
export function mirchi(){const A='#f08a2c',D='#b8460f',CR='#ffeccd';
  const hc=(x,y,z)=>{const f=abs(x);let c=C3(A);if(z>-.05){const m=sm(-.02,-.14,y-f*.18);c.lerp(C3(CR),m)}
    let s=0;if(y>.16&&z>-.3){s=max(s,sm(.050,.028,f),sm(.045,.025,abs(f-.15-.10*(y-.2))))*sm(.16,.24,y)}if(f>.42)for(const q of[.10,-.02])s=max(s,sm(.040,.022,abs(y-q-.12*(f-.5)))*sm(.44,.52,f));return s>0?c.lerp(C3(D),s*.9):c};
  const str=(f,w)=>(x,y,z)=>mixc(A,D,.9*sm(.45,.75,sin(y*f+w)));
  return katze({A,paw:CR,tuft:CR,muz:CR,lock:D,nose:0xe8705c,wh:0xfff4e0,iris:0x3f9e3a,lid:0xd87820,lash:0x4a2010,brow:0x8a3208,tr:.095,tl:.075,bl:'#ff6a55',
    bc:(x,y,z)=>z>.12&&abs(x)<.25&&y<.40?C3(CR):str(26,.5)(x,y,z),ac:str(30,1),hc,ec:(x,y,z)=>mixc(A,D,sm(.10,.26,y)),tc:i=>i==7?CR:i%2?D:A,
    kragen:b=>{const m=std(0x2f9e4a,{roughness:.85,sheen:1}),s=new T.Mesh(new T.TorusGeometry(.275,.082,14,40),m);s.rotation.x=PI/2-.08;s.castShadow=true;at(s,0,1.18,.02,b);const p=new T.Group();at(p,0,1.12,.33,b);
      const tg=ell(.23,.20,.05,26),a=tg.attributes.position;for(let i=0;i<a.count;i++){const u=(.20-a.getY(i))/.40;a.setX(i,a.getX(i)*(1.12-.95*u))}tg.computeVertexNormals();const t=new T.Mesh(tg,m);t.position.set(0,-.11,.05);t.rotation.x=-.16;t.castShadow=true;p.add(t);
      // small red chilli brooch
      const c=new T.CatmullRomCurve3([V(-.05,.03,0),V(.0,.0,0),V(.035,-.06,0),V(.03,-.13,0)]),ch=new T.Mesh(new T.TubeGeometry(c,14,.032,10),std(0xe0201c,{roughness:.2,clearcoat:1}));const q=ch.geometry.attributes.position,uv=ch.geometry.attributes.uv;for(let i=0;i<q.count;i++){const u=uv.getX(i),k=c.getPoint(u),f=1-.92*Math.pow(u,2.2);q.setXYZ(i,k.x+(q.getX(i)-k.x)*f,k.y+(q.getY(i)-k.y)*f,k.z+(q.getZ(i)-k.z)*f)}ch.geometry.computeVertexNormals();const br=new T.Group();br.add(ch);at(ball(std(0xfff2d0),.036,.036,.02),-.06,.04,0,br).scale.set(0,0,0);at(cap(std(0x1d6a28),.013,.06),-.075,.06,0,br).rotation.z=.8;at(ball(std(0x1d6a28),.036,.02,.034),-.05,.032,0,br).rotation.z=.7;at(br,-.005,-.06,.115,p);return p}})}
export function matku(){const A='#8a5230',CR='#ffdcae',D='#5e3219';
  const g=new T.Group(),hip=new T.Group(),body=new T.Group();g.add(hip);hip.add(body);
  at(fur(ell(.47,.56,.42,48),{len:.08,n:14,freq:38,vc:(x,y,z)=>z>.16&&hypot(x/.31,(y+.06)/.40)<1?CR:A}),0,.84,0,body);
  const legs=[-1,1].map(s=>{const p=new T.Group();at(p,s*.24,.46,.02,g);at(fur(ell(.16,.27,.17,20),{color:A,len:.05,n:8,freq:36}),0,-.08,0,p);at(fur(ell(.18,.115,.29,24),{color:CR,len:.03,n:7,freq:44}),0,-.345,.11,p);return p});
  const arms=[-1,1].map(s=>at(limb(A,.10,.34,.30,CR,1.42),s*.40,1.20,.06,body));
  const head=new T.Group();at(head,0,1.80,.05,body);
  const mask=(x,y,z)=>{if(z<.02)return 9;const e=min(hypot((abs(x)-.215)/.25,(y-.10)/.27),hypot(x/.42,(y+.22)/.27));return e};
  head.add(fur(ell(.61,.56,.51,84),{len:.075,n:17,freq:44,vc:blush((x,y,z)=>mixc(CR,A,sm(.94,1.06,mask(x,y,z))),.40,-.13,.15,'#ff7a66',.75)}));
  at(fur(ell(.335,.235,.24,40),{color:CR,len:.030,n:10,freq:56}),0,-.21,.41,head);
  const jaw=new T.Group();at(jaw,0,-.34,.32,head);at(fur(ell(.22,.10,.18,28),{color:CR,len:.030,n:8,freq:56}),0,-.02,.10,jaw);
  for(const s of[-1,1])at(ball(std(0x6a3420,{roughness:.6}),.022,.016,.014),s*.042,-.115,.640,head);at(ball(std(0xeab088,{roughness:.7}),.085,.05,.05),0,-.100,.615,head);
  const mo=mouth(.165);at(mo,0,-.285,.632,head);mo.rotation.x=.12;
  const eyes=[-1,1].map(s=>{const e=eye(.178,0x8a4a18,0xd9a473);at(e,s*.205,.105,.432,head);e.rotation.y=s*.13;return e});
  const brow=brows(head,.215,.365,.415,0x4a2410,.032,.13);
  const ears=[-1,1].map(s=>{const p=new T.Group();at(p,s*.57,.02,-.02,head);at(fur(ell(.215,.235,.10,30),{color:A,len:.05,n:9,freq:36}),s*.15,0,0,p);at(fur(ell(.145,.165,.05,24),{color:'#f6b48e',len:.022,n:6,freq:50}),s*.155,0,.092,p);return p});
  const lock=new T.Group();at(lock,0,.53,.06,head);for(let i=0;i<5;i++){const q=(i-2),c=fur(taper(ell(.095,.16-.012*abs(q),.09,20),.55,1.6),{color:D,len:.10,n:12,freq:24,droop:-.35});at(c,q*.075,.03-.02*abs(q),.02*(i%2),lock);c.rotation.z=-q*.42+.12;c.rotation.x=.25*(i%2?1:-.6)}
  const tail=new T.Group();at(tail,0,.46,-.34,body);const seg=[];let par=tail;for(let i=0;i<11;i++){const s=new T.Group();s.position.y=i?.135:0;at(fur(ell(.072,.115,.072,18),{color:i>8?D:A,len:.05,n:8,freq:38}),0,.07,0,s);par.add(s);seg.push(s);par=s}
  // purple gamchha with golden stripes
  const cv=document.createElement('canvas');cv.width=cv.height=64;const c=cv.getContext('2d');c.fillStyle='#7a35b8';c.fillRect(0,0,64,64);c.fillStyle='#ffc93a';c.fillRect(0,10,64,5);c.fillRect(0,20,64,3);c.fillStyle='rgba(255,170,230,.45)';c.fillRect(12,0,8,64);c.fillRect(42,0,4,64);
  const tx=new T.CanvasTexture(cv);tx.wrapS=tx.wrapT=T.RepeatWrapping;tx.repeat.set(12,2);tx.colorSpace=T.SRGBColorSpace;const sc=new T.Mesh(new T.TorusGeometry(.33,.10,16,48),std(0xffffff,{map:tx,roughness:.9}));sc.rotation.x=PI/2-.08;sc.castShadow=true;at(sc,0,1.34,.03,body);
  const t2=tx.clone();t2.repeat.set(1.4,2.2);t2.needsUpdate=true;const m2=std(0xffffff,{map:t2,roughness:.9}),fl=new T.Group();at(fl,.20,1.29,.40,body);for(const[x,r,l]of[[-.05,.10,.24],[.07,-.22,.20]]){const m=ball(m2,.085,l,.030);m.position.set(x,-l*.85,.02);m.rotation.z=r;m.rotation.x=-.12;fl.add(m)}fl.add(ball(m2,.085,.075,.07));
  g.userData={hip,body,head,arms,legs,eyes,brow,mo,jaw,ears,seg,tail,scarf:fl,lock};return g}
// ---- props
const rt=(()=>{const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');let s=11;const R=()=>(s=s*16807%2147483647)/2147483647;const g=x.createRadialGradient(256,256,60,256,256,256);g.addColorStop(0,'#d9a255');g.addColorStop(.75,'#c98a3e');g.addColorStop(1,'#a06426');x.fillStyle=g;x.fillRect(0,0,512,512);for(let i=0;i<60;i++){const a=R()*6.28,r=Math.sqrt(R())*225,q=5+R()*R()*26,X=256+r*cos(a),Y=256+r*sin(a),h=x.createRadialGradient(X,Y,0,X,Y,q);h.addColorStop(0,`rgba(${R()<.5?'122,62,20':'160,92,36'},${.55+.35*R()})`);h.addColorStop(1,'rgba(160,92,36,0)');x.fillStyle=h;x.fillRect(X-q,Y-q,2*q,2*q)}const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t})();
const rm=std(0xffffff,{map:rt,roughness:.85,envMapIntensity:.6});
// flat bread lying in the xz plane; side: 0 whole, -1 big left part, 1 small right part; bites [[x,z,r]..] in roti coordinates
export function roti(side=0,bites=[],R=.42,cut=.09){const P=[],q=(x,y)=>{for(const[a,b,r]of bites){const d=hypot(x-a,y-b);if(d<r){const X=side?side*.17+.05:0,l=hypot(X-x,y)||1,ux=(X-x)/l,uy=-y/l,q=(x-a)*ux+(y-b)*uy,k=-q+Math.sqrt(q*q-d*d+r*r);x+=ux*k;y+=uy*k}}P.push(new T.Vector2(x,y))},n=130,a0=Math.acos(cut/R);
  const rr=a=>R*(1+.018*sin(a*3+1)+.012*sin(a*7));if(!side)for(let i=0;i<n;i++){const a=i/n*2*PI;q(rr(a)*cos(a),rr(a)*sin(a))}
  else{const f=side<0?a0:-a0,t=side<0?2*PI-a0:a0;for(let i=0;i<=n;i++){const a=f+(t-f)*i/n;q(rr(a)*cos(a),rr(a)*sin(a))}const y0=rr(t)*sin(t),y1=rr(f)*sin(f);for(let i=1;i<40;i++){const u=i/40;q(cut+.012*sin(u*25)+side*.008,y0+(y1-y0)*u)}}
  let cx=0,cy=0;if(side||bites.length){for(const p of P){cx+=p.x;cy+=p.y}cx/=P.length;cy/=P.length}
  const g=new T.ExtrudeGeometry(new T.Shape(P),{depth:.022,bevelEnabled:true,bevelThickness:.012,bevelSize:.012,bevelSegments:3,steps:1}),p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i);u.setXY(i,.5+x/(2.15*R),.5+y/(2.15*R));p.setX(i,x-cx);p.setY(i,y-cy)}
  g.rotateX(-PI/2);g.computeVertexNormals();const m=new T.Mesh(g,rm);m.castShadow=m.receiveShadow=true;const o=new T.Group();o.add(m);g.computeBoundingBox();o.userData.zm=g.boundingBox.max.z;return o}
const ms=()=>std(0xe8b23c,{metalness:.65,roughness:.28,envMapIntensity:1.7,emissive:0x4a2a00,emissiveIntensity:.35,side:T.DoubleSide});
export function thali(R=.5){const m=ms(),g=new T.Mesh(new T.LatheGeometry([[0,0],[.84,0],[.93,.03],[1,.10],[1.03,.11],[1.03,.095],[.95,.012],[.86,-.02],[0,-.02]].map(p=>new T.Vector2(p[0]*R,p[1]*R*1.1+.02)),56),m);g.castShadow=g.receiveShadow=true;const o=new T.Group();o.add(g);return o}
export function laddu(r=.14){const g=new T.Group(),q=ell(1,1,1,44),p=q.attributes.position,c=new Float32Array(p.count*3),k=new T.Color();for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),n=sin(x*19+2*sin(y*13))*sin(y*17+1.5*sin(z*15))*sin(z*21+x*9),f=r*(1+.045*n);p.setXYZ(i,x*f,y*f*.96,z*f);k.setHSL(.082+.012*n,.98,.27+.08*n);c.set([k.r,k.g,k.b],i*3)}q.setAttribute('color',new T.BufferAttribute(c,3));q.computeVertexNormals();const m=new T.Mesh(q,std(0xffffff,{vertexColors:true,roughness:.5,clearcoat:.35}));m.castShadow=m.receiveShadow=true;g.add(m);
  for(const[a,b]of[[.2,1.2],[1.6,.9],[3.0,1.05],[4.4,.8],[5.5,1.3],[.9,.35],[3.8,.3]]){const s=ball(std(0x8fbf4a,{roughness:.6}),.018,.010,.030);s.position.set(r*1.0*cos(b)*sin(a),r*.97*sin(b),r*1.0*cos(b)*cos(a));s.lookAt(0,0,0);g.add(s)}return g}
export function taraazu(){const g=new T.Group(),m=ms(),wd=std(0x8a4a24,{roughness:.6});const add=(o,x,y,z,p=g)=>{o.castShadow=o.receiveShadow=true;return at(o,x,y,z,p)};
  add(new T.Mesh(new T.CylinderGeometry(.30,.36,.09,40),wd),0,.045,0);add(new T.Mesh(new T.CylinderGeometry(.20,.26,.07,40),wd),0,.12,0);add(new T.Mesh(new T.LatheGeometry([[.075,0],[.05,.05],[.035,.12],[.032,.5],[.05,.54],[.032,.58],[.030,1.0],[.05,1.05],[.02,1.10],[.045,1.15],[0,1.20]].map(p=>new T.Vector2(...p)),24),m),0,.13,0);
  const beam=new T.Group();at(beam,0,1.17,.0,g);const L=.80,c=new T.CatmullRomCurve3([V(-L,.03,0),V(-L*.8,-.03,0),V(-.3,.03,0),V(0,.055,0),V(.3,.03,0),V(L*.8,-.03,0),V(L,.03,0)]);add(new T.Mesh(new T.TubeGeometry(c,50,.027,12),m),0,0,0,beam);at(ball(m,.07,.07,.05),0,.04,0,beam);for(const s of[-1,1])at(ball(m,.042,.042,.042),s*L,.03,0,beam);
  const pans=[-1,1].map(s=>{const p=new T.Group();g.add(p);const H=.56,rp=.37;for(let i=0;i<3;i++){const a=i/3*2*PI+(s>0?.5:.5),q=new T.Mesh(new T.TubeGeometry(new T.LineCurve3(V(0,0,0),V(rp*.97*sin(a),-H,rp*.97*cos(a))),1,.008,6),std(0xb03030));p.add(q)}
    const pn=new T.Mesh(new T.LatheGeometry([[0,-.075],[.16,-.068],[.29,-.035],[.37,.012],[.385,.012],[.375,0],[.30,-.052],[.16,-.088],[0,-.095]].map(q=>new T.Vector2(...q)),48),m);pn.castShadow=pn.receiveShadow=true;pn.position.y=-H;p.add(pn);const top=new T.Group();top.position.y=-H-.05;top.rotation.x=.95;top.scale.setScalar(.95);p.add(top);p.userData={top};return p});
  g.userData={pans,set(t,sw=0){beam.rotation.z=-t;pans.forEach((p,i)=>{const s=i?1:-1;p.position.set(s*L*cos(t),1.17+.02-s*L*sin(t),0);p.rotation.set(sw*.5,0,sw)})}};g.userData.set(0);return g} // t>0: right pan (x>0) goes down
