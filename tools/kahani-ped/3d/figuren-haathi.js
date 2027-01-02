// Characters and props of "Haathi aur Chuhe": gajju() elephant boy, maus(o) with tinni() golu() nani() and two town mice, netz() old net
import {T,fur,ell,at,ball,cap,eye,mouth,std} from '/kit.js';
import {taper} from '/figuren-neela-siyar.js';
const V=(x,y,z)=>new T.Vector3(x,y,z),{sin,cos,abs,min,max,PI,hypot}=Math;
const sm=(a,b,x)=>{x=max(0,min(1,(x-a)/(b-a)));return x*x*(3-2*x)};
const mixc=(a,b,t)=>new T.Color(a).lerp(new T.Color(b),max(0,min(1,t)));
const blush=(f,x0,y0,r,c,k)=>(x,y,z)=>{const d=hypot(abs(x)-x0,(y-y0)*1.25)/r;return z>0&&d<1?mixc(f(x,y,z),c,k*(1-d*d)):f(x,y,z)};
const brows=(head,x,y,z,col,r,l)=>[-1,1].map(s=>{const p=new T.Group(),o=cap(std(col,{roughness:.9}),r,l);o.rotation.z=PI/2;o.rotation.y=-s*.28;p.add(o);at(p,s*x,y,z,head);return p});
const gold=()=>std(0xffc02e,{metalness:.55,roughness:.24,envMapIntensity:1.6,emissive:0x5a3200,emissiveIntensity:.4,side:T.DoubleSide});
function glied(F,col,r,l1,l2,hand,hr){const s=new T.Group(),e=new T.Group();at(F(new T.CapsuleGeometry(r,l1,8,20),col),0,-l1/2,0,s);at(e,0,-l1,0,s);at(F(new T.CapsuleGeometry(r*.94,l2,8,20),col),0,-l2/2,0,e);const h=at(F(ell(r*hr,r*hr*.95,r*hr,26),hand),0,-l2-r*.5,0,e);s.userData={e,h};return s}

export function gajju(){
  const g=new T.Group(),hip=new T.Group(),body=new T.Group();g.add(hip);hip.add(body);const A='#86a5cb',L='#c9daee',P='#f4aeb4',o0={len:.03,n:7,freq:44};const F=(q,c)=>fur(q,{color:c,...o0});
  at(fur(ell(.80,.86,.72,46),{...o0,vc:(x,y,z)=>mixc(A,L,z>0?sm(1.06,.92,hypot(x/.50,(y+.10)/.62)):0)}),0,1.02,0,body);
  const legs=[-1,1].map(s=>{const p=new T.Group();at(p,s*.39,.52,.04,g);at(F(new T.CapsuleGeometry(.28,.18,8,24),A),0,-.12,0,p);at(F(ell(.33,.17,.35,26),A),0,-.34,.05,p);for(let i=-1;i<2;i++)at(ball(std(0xfff0e0,{roughness:.4}),.078,.068,.045),i*.16,-.375,.365-.05*i*i,p);return p});
  const arms=[-1,1].map(s=>at(glied(F,A,.175,.30,.26,A,1.20),s*.68,1.52,.06,body));
  const head=new T.Group();at(head,0,2.20,.10,body);
  head.add(fur(ell(.82,.74,.69,64),{...o0,vc:blush(()=>A,.56,-.18,.19,'#ff8f9a',.85)}));
  for(const s of[-1,1])at(F(ell(.36,.26,.34,28),A),s*.20,.50,-.02,head);          // two forehead bumps
  at(F(ell(.44,.26,.30,30),L),0,-.44,.34,head);
  const lock=new T.Group();at(lock,0,.70,.08,head);for(let i=0;i<5;i++){const q=i-2,c=fur(taper(ell(.085,.20-.02*abs(q),.08,20),.55,1.5),{color:'#3d5f96',len:.07,n:10,freq:26,droop:-.3});at(c,q*.07,.07-.02*abs(q),.03*(i%2),lock);c.rotation.z=-q*.34+.25;c.rotation.x=.20*(i%2?1:-.5)}
  const trunk=new T.Group();at(trunk,0,-.06,.60,head);const tr=[];let par=trunk;for(let i=0;i<10;i++){const s=new T.Group(),r=.215-.0120*i;s.position.y=i?-.115:0;at(F(ell(r,.125,r,22),A),0,-.03,0,s);if(i==9)at(ball(std(P,{roughness:.7}),.068,.03,.068),0,-.135,0,s);par.add(s);tr.push(s);par=s}
  const iv=std(0xfff6e2,{roughness:.3,clearcoat:.6});for(const s of[-1,1]){const t=cap(iv,.055,.13);at(t,s*.30,-.43,.60,head);t.rotation.set(-1.0,0,s*.25)}
  const ears=[-1,1].map(s=>{const p=new T.Group();at(p,s*.68,.10,-.08,head);const bend=(q,a,b)=>{const t=q.attributes.position;for(let i=0;i<t.count;i++){const y=t.getY(i)/b;t.setX(i,t.getX(i)*(1+.16*y));t.setZ(i,t.getZ(i)+.10*Math.pow(t.getX(i)/a,2))}q.computeVertexNormals();return q};at(F(bend(ell(.54,.62,.08,40),.54,.62),A),s*.45,0,0,p);at(fur(bend(ell(.40,.48,.04,34),.54,.48),{color:P,len:.02,n:5,freq:46}),s*.47,0,.066,p);return p});
  const eyes=[-1,1].map(s=>{const e=eye(.215,0x6a4220,0x7391ba);at(e,s*.345,.09,.535,head);e.rotation.y=s*.24;return e});
  const brow=brows(head,.34,.415,.60,0x3d5f96,.032,.16);
  const mo=mouth(.19);at(mo,0,-.47,.655,head);
  // red forehead cloth with golden rim
  const au=gold(),ro=std(0xe02d45,{roughness:.75,sheen:1,side:T.DoubleSide}),st=new T.Group();at(st,0,0,0,head);
  const fl=(w,h,m,o)=>{const q=new T.PlaneGeometry(1,1,18,18),a=q.attributes.position;for(let i=0;i<a.count;i++){const u=a.getX(i)*2,v=a.getY(i)+.5,wd=w*(.25+.75*sm(0,.75,v)),x=u*wd,y=.34+(v*h)+(1-abs(u))*-.10*(1-v);const R=.80+o,yy=min(.97,y/(.74+o+.035)),zz=.69+o+.045;a.setXYZ(i,x,y,zz*Math.sqrt(max(.02,1-yy*yy*.86-(x/R)*(x/R))))}q.computeVertexNormals();const k=new T.Mesh(q,m);k.castShadow=true;st.add(k)};fl(.27,.36,au,.030);fl(.225,.315,ro,.048);
  for(const[x,y]of[[0,.42],[-.085,.50],[.085,.50],[0,.58],[-.15,.60],[.15,.60]]){const z=.785*Math.sqrt(1-Math.pow(y/.82,2)*.86-(x/.86)**2);at(ball(y==.50||y==.60?std(0xfff3d0,{roughness:.3}):au,.030,.030,.02),x,y,z+.002,st)}
  at(ball(std(0x21b0a0,{roughness:.1,clearcoat:1}),.055,.065,.04),0,.505,.69,st);at(ball(au,.05,.06,.035),0,.30,.735,st);
  // bell on a red cord
  const sc=new T.Mesh(new T.TorusGeometry(.545,.045,12,50),std(0xe02d45,{roughness:.8}));sc.rotation.x=PI/2+.16;sc.castShadow=true;at(sc,0,1.66,.08,body);
  const scarf=new T.Group();at(scarf,0,1.55,.66,body);const be=new T.Mesh(new T.LatheGeometry([[.0,.02],[.07,.01],[.10,-.05],[.115,-.15],[.16,-.22],[.155,-.235],[.0,-.20]].map(p=>new T.Vector2(...p)),30),au);be.castShadow=true;scarf.add(be);at(ball(std(0x7a4a10,{roughness:.4}),.045,.05,.045),0,-.235,0,scarf);
  // short tail
  const tail=new T.Group();at(tail,0,.85,-.68,body);tail.rotation.x=-.5;const ts=cap(std(0x86a5cb,{roughness:.9}),.05,.42);at(ts,0,-.22,0,tail);at(fur(ell(.09,.14,.09,16),{color:'#3d5f96',len:.09,n:9,freq:22}),0,-.50,0,tail);
  g.userData={hip,body,head,arms,legs,eyes,brow,mo,ears,tr,tail,scarf,lock};return g}

// o: A fur, B belly, E inner ear, iris, kleid(body,head) clothes, q quality 0..1
export function maus(o){const Q=o.q??1,n=x=>max(4,Math.round(x*Q)),{A,B}=o;
  const g=new T.Group(),hip=new T.Group(),body=new T.Group();g.add(hip);hip.add(body);const F=(q,c)=>fur(q,{color:c,len:.05,n:n(9),freq:40});
  at(fur(ell(.40,.50,.37,40),{len:.065,n:n(13),freq:42,vc:(x,y,z)=>mixc(A,B,z>0?sm(1.1,.9,hypot(x/.27,(y+.03)/.38)):0)}),0,.72,0,body);
  const pk='#f7b3a8',legs=[-1,1].map(s=>{const p=new T.Group();at(p,s*.20,.42,.02,g);at(F(ell(.15,.24,.17,20),A),0,-.08,0,p);at(fur(ell(.15,.085,.27,22),{color:pk,len:.015,n:4,freq:50}),0,-.335,.10,p);return p});
  const arms=[-1,1].map(s=>at(glied(F,A,.088,.22,.19,pk,1.35),s*.34,1.04,.06,body));
  const head=new T.Group();at(head,0,1.58,.05,body);
  head.add(fur(ell(.60,.52,.50,72),{len:.065,n:n(16),freq:46,vc:blush((x,y,z)=>mixc(A,B,z>.05?sm(-.06,-.18,y-abs(x)*.25):0),.42,-.13,.15,'#ff7d86',.8)}));
  for(const s of[-1,1]){const c=fur(taper(ell(.13,.20,.12,22),.75,1.2),{color:B,len:.085,n:n(10),freq:24});at(c,s*.49,-.22,.04,head);c.scale.set(.9,.66,.9);c.rotation.z=-s*2.1}
  // pointed snout
  const sg=ell(.20,.155,.25,34),a=sg.attributes.position;for(let i=0;i<a.count;i++){const u=max(0,a.getZ(i)/.25),f=1-.42*u*u;a.setX(i,a.getX(i)*f);a.setY(i,a.getY(i)*f+.02*u)}sg.computeVertexNormals();at(fur(sg,{color:B,len:.030,n:n(9),freq:56}),0,-.13,.44,head);
  at(ball(std(0xf2708a,{roughness:.2,clearcoat:.9}),.068,.055,.05),0,-.085,.70,head);
  const jaw=new T.Group();at(jaw,0,-.255,.40,head);at(fur(ell(.13,.07,.13,22),{color:B,len:.028,n:n(8),freq:54}),0,-.01,.05,jaw);
  const mo=mouth(.105);at(mo,0,-.225,.610,head);mo.rotation.x=.12;const tz=std(0xffffff,{roughness:.2,clearcoat:.5});for(const s of[-1,1]){const t=new T.Mesh(new T.CapsuleGeometry(.026,.032,6,12),tz);t.scale.z=.5;at(t,s*.027,-.235,.652,head)}
  for(const s of[-1,1])for(let i=0;i<3;i++){const w=cap(std(0xfff4e6,{roughness:.4}),.006,.34);w.castShadow=false;w.position.set(s*(.33+.02*i),-.10-.05*i,.56-.02*i);w.rotation.set(0,s*.45,s*(PI/2-.18+.18*i));head.add(w)}
  const eyes=[-1,1].map(s=>{const e=eye(.178,o.iris,o.lid);at(e,s*.235,.075,.415,head);e.rotation.y=s*.17;if(o.lash)for(let i=0;i<3;i++){const l=cap(std(0x3a2020),.011,.07);l.position.set(s*(.60+.24*i)*.178,(.98-.20*i)*.178,(.62-.12*i)*.178);l.rotation.z=-s*(.55+.30*i);l.rotation.x=.5;e.add(l)}return e});
  const brow=brows(head,.24,.345,.43,o.brow,.022,.11);
  const ears=[-1,1].map(s=>{const p=new T.Group();at(p,s*.42,.36,-.04,head);const dish=(r,d)=>{const q=ell(r,r*1.03,d,36),t=q.attributes.position;for(let i=0;i<t.count;i++)t.setZ(i,t.getZ(i)+.28*(t.getX(i)**2+t.getY(i)**2));q.computeVertexNormals();return q};at(fur(dish(.335,.07),{color:A,len:.040,n:n(9),freq:44}),s*.16,.24,0,p);const im=new T.Mesh(dish(.262,.035),std(o.E||0xf79aa8,{roughness:.9}));im.receiveShadow=true;at(im,s*.16,.235,.085,p);p.rotation.z=-s*.12;return p});
  const lock=new T.Group();at(lock,0,.49,.10,head);for(let i=-1;i<2;i++){const c=fur(taper(ell(.07,.12,.065,18),.55,1.6),{color:o.lock||A,len:.07,n:n(10),freq:26,droop:-.35});at(c,i*.06,.02-.02*abs(i),0,lock);c.rotation.z=-i*.6;c.rotation.x=.35}
  const tail=new T.Group();at(tail,0,.36,-.32,body);const seg=[],tm=std(0xf2a79c,{roughness:.7});let par=tail;for(let i=0;i<12;i++){const s=new T.Group();s.position.y=i?.105:0;const c=cap(tm,.042-.0024*i,.10);at(c,0,.05,0,s);par.add(s);seg.push(s);par=s}
  const scarf=new T.Group();body.add(scarf);o.kleid(body,head,scarf);
  g.userData={hip,body,head,arms,legs,eyes,brow,mo,jaw,ears,seg,tail,scarf,lock};return g}
const stoff=(a,f,rx,ry)=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');x.fillStyle=a;x.fillRect(0,0,128,128);f(x);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);return std(0xffffff,{map:t,roughness:.85,sheen:.6,side:T.DoubleSide})};
const bluete=(c,k)=>{const g=new T.Group();for(let j=0;j<5;j++){const a=j*1.2566;const m=ball(std(c,{roughness:.55}),.068,.10,.028);m.position.set(.095*sin(a),.095*cos(a),0);m.rotation.z=-a;g.add(m)}at(ball(std(0xffd23a,{roughness:.6}),.055,.055,.04),0,0,.015,g);g.scale.setScalar(k);return g};
const rock=(m,r1,h)=>{const p=[];for(let i=0;i<=12;i++){const u=i/12;p.push(new T.Vector2(.445+(r1-.445)*Math.pow(u,1.25)+.02*sin(u*PI),-h*u))}const q=new T.LatheGeometry(p,72),a=q.attributes.position;for(let i=0;i<a.count;i++){const x=a.getX(i),z=a.getZ(i),u=-a.getY(i)/h,t=Math.atan2(z,x),f=1+.055*u*sin(t*13);a.setX(i,x*f);a.setZ(i,z*f)}q.computeVertexNormals();const o=new T.Mesh(q,m);o.castShadow=o.receiveShadow=true;return o};
export const tinni=(q=1)=>maus({q,A:'#d9a878',B:'#fff0da',iris:0x3a8f5a,lid:0xc89468,brow:0x7a4a28,lock:'#b9834f',lash:1,kleid(b,h,sc){
  const m=stoff('#e0257f',x=>{x.fillStyle='#ffd23a';for(let j=0;j<4;j++)for(let i=0;i<4;i++){x.beginPath();x.arc(16+i*32+(j%2)*16,14+j*24,4.5,0,7);x.fill()}x.fillRect(0,0,128,16);x.fillStyle='#fff3d8';x.fillRect(0,19,128,4)},9,1);at(rock(m,.60,.40),0,.74,0,sc);
  const bd=new T.Mesh(new T.TorusGeometry(.445,.036,10,44),gold());bd.rotation.x=PI/2;at(bd,0,.745,0,sc);
  const f=bluete(0xff5a3c,1.35);at(f,.34,.40,.25,h);f.rotation.set(-.35,.5,-.2);
  for(let i=0;i<13;i++){const a=(i/12-.5)*2.6;at(ball(std([0xffd23a,0xff5a3c][i%2],{roughness:.3,clearcoat:.7}),.036,.036,.036),.305*sin(a),1.13-.10*cos(a),.03+.30*cos(a),b)}}});
export const golu=(q=1)=>maus({q,A:'#9a7f78',B:'#f6e6dc',iris:0x7a4a20,lid:0x8a7068,brow:0x4a3430,lock:'#6f5650',kleid(b,h,sc){
  const m=stoff('#1e9fd8',x=>{x.fillStyle='#ffffff';for(let j=0;j<4;j++)x.fillRect(0,j*32,128,12)},1,2);const q=ell(.475,.40,.455,44);const v=new T.Mesh(q,m);v.castShadow=v.receiveShadow=true;at(v,0,.795,-.005,b);
  const k=new T.Group();at(k,-.06,.44,.02,h);k.rotation.set(-.12,0,.16);const c=new T.Mesh(new T.CylinderGeometry(.24,.29,.20,40),std(0xffb01c,{roughness:.8,sheen:1}));c.castShadow=true;at(c,0,.10,0,k);const d=new T.Mesh(new T.SphereGeometry(.24,32,10,0,6.3,0,PI/2),c.material);d.scale.y=.28;at(d,0,.20,0,k);const r=new T.Mesh(new T.TorusGeometry(.287,.022,10,44),std(0xd82a4a));r.rotation.x=PI/2;at(r,0,.02,0,k);for(let i=0;i<12;i++){const a=i/12*2*PI;at(ball(std(0xffffff,{roughness:.2}),.022,.022,.012),.272*sin(a),.10,.272*cos(a),k).rotation.y=a}}});
export const nani=(q=.6)=>maus({q,A:'#cfc8cf',B:'#ffffff',iris:0x5a6a9a,lid:0xb8b0ba,brow:0x8f8792,lock:'#ffffff',kleid(b,h,sc){
  const m=stoff('#2f9e6a',x=>{x.fillStyle='#ffe9a8';x.fillRect(0,0,128,10);x.fillRect(0,16,128,4);for(let i=0;i<4;i++){x.beginPath();x.arc(16+i*32,70,6,0,7);x.fill()}},8,1);at(rock(m,.60,.42),0,.76,0,sc);const s=new T.Mesh(new T.TorusGeometry(.33,.10,14,40),m);s.rotation.x=PI/2-.1;s.castShadow=true;at(s,0,1.10,.02,b);
  const g=gold();for(const z of[-1,1]){const r=new T.Mesh(new T.TorusGeometry(.19,.015,10,40),g);at(r,z*.235,.05,.60,h);r.rotation.y=z*.17}const br=cap(g,.013,.05);br.rotation.z=PI/2;at(br,0,.07,.64,h)}});
export const pagdi=(q=.5)=>maus({q,A:'#b98a5a',B:'#fbe8cc',iris:0x4a3a20,lid:0xa87a4c,brow:0x5a3818,kleid(b,h,sc){const m=std(0xff7a1c,{roughness:.85,sheen:1});for(let i=0;i<3;i++){const r=new T.Mesh(new T.TorusGeometry(.30-.05*i,.10,14,40),[m,std(0xffa23a,{roughness:.85}),m][i]);r.rotation.set(PI/2+.12*(i%2?1:-1),0,0);r.castShadow=true;at(r,0,.46+.10*i,.0,h)}at(ball(m,.17,.10,.17),0,.72,0,h);at(ball(gold(),.06,.07,.04),0,.50,.39,h);const s=new T.Mesh(new T.TorusGeometry(.30,.075,12,36),std(0x3a7ae0,{roughness:.8}));s.rotation.x=PI/2;at(s,0,1.10,.02,b)}});
export const lila=(q=.5)=>maus({q,A:'#8a8f9c',B:'#eef0f6',iris:0x8a4a9a,lid:0x7a7f8c,brow:0x4a4e5a,lash:1,kleid(b,h,sc){const m=stoff('#7a3fd0',x=>{x.fillStyle='#ffb0e0';x.fillRect(0,0,128,12);for(let j=0;j<3;j++)for(let i=0;i<4;i++)x.fillRect(12+i*32+(j%2)*16,36+j*30,8,8)},8,1);at(rock(m,.60,.40),0,.74,0,sc);const f=bluete(0xffffff,1.2);at(f,-.34,.40,.25,h);f.rotation.set(-.35,-.5,.2)}});

// the net: two halves that meet in front; thick rope around the belly with a knot; set(open 0..1, zug=tension)
const TAU=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d');x.fillStyle='#e0bd85';x.fillRect(0,0,64,64);x.strokeStyle='#8a6232';x.lineWidth=7;for(let i=-2;i<5;i++){x.beginPath();x.moveTo(i*32,0);x.lineTo(i*32+32,64);x.stroke()}const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;return t})();
export function seil(pts,r,rep=14){const t=TAU.clone();t.repeat.set(rep,1);t.needsUpdate=true;const c=new T.CatmullRomCurve3(pts),m=new T.Mesh(new T.TubeGeometry(c,pts.length*4,r,8),std(0xffffff,{map:t,roughness:.95,envMapIntensity:.4}));m.castShadow=m.receiveShadow=true;return m}
export function netz(){const g=new T.Group(),R=y=>y<.9?1.0+.16*Math.pow(1-y/.9,2):1.0-.34*Math.pow((y-.9)/.92,2.2),H=1.82,half=[-1,1].map(s=>{const h=new T.Group();g.add(h);
    const pt=(a,y,k=0)=>V(s*(R(y)+k)*sin(a),y,(R(y)+k)*.97*cos(a));
    for(const d of[1,-1])for(let i=-3;i<9;i++){const P=[];for(let j=0;j<=14;j++){const u=j/14,a=(i+(d>0?0:0))*.42+d*u*1.25;if(a<-.02||a>PI+.02)continue;P.push(pt(a,.03+u*(H-.03)))}if(P.length>2)h.add(seil(P,.020,P.length*1.3))}
    for(const y of[H,.03]){const P=[];for(let j=0;j<=16;j++)P.push(pt(j/16*PI,y));h.add(seil(P,.030,26))}
    {const P=[];for(let j=0;j<=12;j++)P.push(pt(0,.03+j/12*(H-.03)));h.add(seil(P,.026,20))}
    const P=[];for(let j=0;j<=18;j++)P.push(pt(.10+j/18*(PI-.10),.40,.03));h.add(seil(P,.052,16));return h});
  const kn=new T.Group();at(kn,0,.40,1.09,g);const z=std(0xffffff,{map:TAU,roughness:.95});for(const[a,b]of[[.75,.0],[-.75,.02],[0,.05]]){const t=new T.Mesh(new T.TorusGeometry(.085,.048,10,26),z);t.rotation.z=a;t.rotation.y=a;t.scale.set(1.3,1,1.2);t.castShadow=true;at(t,0,0,b,kn)}
  g.userData={half,kn,set(k,t=0){half.forEach((h,i)=>{const s=i?1:-1,e=k*k*(3-2*k);h.position.set(s*.55*e,0,-.35*e);h.rotation.set(0,s*.35*e,-s*.55*sin(e*PI)*.5);h.scale.set(1+.15*e,max(.07,1-.93*e),1+.1*e)});kn.visible=k<=.001}};g.userData.set(0);return g}
