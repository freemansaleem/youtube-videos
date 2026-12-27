import bpy,math,random,sys,time
from mathutils import Vector as V
W,SAMP,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;random.seed(4)
P=lambda x,y,z:(x,-z,y)   # y-up numbers -> blender
def link(o):S.collection.objects.link(o);return o
def lin(h): h=h.lstrip('#');return tuple(((int(h[i:i+2],16)/255)**2.2) for i in(0,2,4))
def mat(n,c,rough=.5,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*lin(c),1);b.inputs['Roughness'].default_value=rough
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def ell(parts,vox=.035,name='o',smooth=6):
    bpy.ops.object.select_all(action='DESELECT');L=[]
    for (x,y,z,a,b,c) in parts:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=24,location=P(x,y,z));o=bpy.context.object;o.scale=(a,c,b);L.append(o)
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0]
    if len(L)>1:bpy.ops.object.join()
    bpy.ops.object.transform_apply(location=False,rotation=True,scale=True);o=bpy.context.object;o.name=name
    r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=vox;bpy.ops.object.modifier_apply(modifier='r')
    r=o.modifiers.new('s','SMOOTH');r.factor=.5;r.iterations=smooth;bpy.ops.object.modifier_apply(modifier='s');bpy.ops.object.transform_apply(location=True);bpy.ops.object.shade_smooth();return o
def paint(o,f,A,B,var=.22):
    uv=o.data.uv_layers.new(name='UVMap');F=[max(0,min(1,f(v.co.x,v.co.z,-v.co.y))) for v in o.data.vertices]
    for l in o.data.loops: uv.data[l.index].uv=(F[l.vertex_index]*.98+.01,.5)
    o['cA'],o['cB'],o['var']=A,B,var
def twocol(t,A,B,dim=1.):
    u=t.nodes.new('ShaderNodeUVMap');u.uv_map='UVMap';sp=t.nodes.new('ShaderNodeSeparateXYZ');r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].color=(*[v*dim for v in A],1);e[1].color=(*[v*dim for v in B],1);t.links.new(u.outputs[0],sp.inputs[0]);t.links.new(sp.outputs[0],r.inputs[0]);return r.outputs[0]
def furmat(A,B,var):
    m=bpy.data.materials.new('fur');m.use_nodes=True;t=m.node_tree;t.nodes.clear();out=t.nodes.new('ShaderNodeOutputMaterial');h=t.nodes.new('ShaderNodeBsdfPrincipled')
    hi=t.nodes.new('ShaderNodeHairInfo');hs=t.nodes.new('ShaderNodeHueSaturation');mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=1-var;mr.inputs[4].default_value=1+var
    t.links.new(hi.outputs['Random'],mr.inputs[0]);t.links.new(mr.outputs[0],hs.inputs['Value']);t.links.new(twocol(t,A,B),hs.inputs['Color']);t.links.new(hs.outputs[0],h.inputs['Base Color']);h.inputs['Roughness'].default_value=.48;h.inputs['Specular IOR Level'].default_value=.35;h.inputs['Sheen Weight'].default_value=.25;t.links.new(h.outputs[0],out.inputs[0]);return m
def skinmat(A,B):
    m=bpy.data.materials.new('skin');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];t.links.new(twocol(t,A,B,.6),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;return m
def hair(o,n,L,child=14,droop=(0,0,-.02),rad=.006,rnd=.012,clump=.25,weight=None,seg=4):
    A,B=tuple(o['cA']),tuple(o['cB']);o.data.materials.append(skinmat(A,B));o.data.materials.append(furmat(A,B,o['var']));md=o.modifiers.new('h','PARTICLE_SYSTEM');p=o.particle_systems[0].settings;p.type='HAIR';p.count=n;p.hair_length=L;p.hair_step=seg;p.render_step=3;p.material=2
    p.child_type='INTERPOLATED';p.rendered_child_count=child;p.child_length=1;p.child_radius=.05;p.roughness_1=rnd;p.roughness_2=rnd;p.roughness_endpoint=rnd*1.5;p.clump_factor=clump;p.clump_shape=.2;p.root_radius=1;p.tip_radius=.15;p.radius_scale=rad;p.use_advanced_hair=True;p.object_align_factor=droop;p.factor_random=.006;p.use_hair_bspline=True;p.length_random=.35
    if weight:
        g=o.vertex_groups.new(name='w');[g.add([v.index],max(0,min(1,weight(v.co.x,v.co.z,-v.co.y))),'REPLACE') for v in o.data.vertices];o.particle_systems[0].vertex_group_density='w';o.particle_systems[0].vertex_group_length='w'
def sph(m,x,y,z,a,b=None,c=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,location=P(x,y,z),rotation=rot);o=bpy.context.object;o.scale=(a,c or a,b or a);bpy.ops.object.shade_smooth();o.data.materials.append(m);return o
def eyemat(n,ins,outs):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];tc=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Object'],sp.inputs[0])
    import itertools
    sq=[]
    for ax in('X','Z'): q=t.nodes.new('ShaderNodeMath');q.operation='MULTIPLY';t.links.new(sp.outputs[ax],q.inputs[0]);t.links.new(sp.outputs[ax],q.inputs[1]);sq.append(q)
    ad=t.nodes.new('ShaderNodeMath');t.links.new(sq[0].outputs[0],ad.inputs[0]);t.links.new(sq[1].outputs[0],ad.inputs[1]);rt=t.nodes.new('ShaderNodeMath');rt.operation='SQRT';t.links.new(ad.outputs[0],rt.inputs[0])
    an=t.nodes.new('ShaderNodeMath');an.operation='ARCTAN2';t.links.new(sp.outputs['X'],an.inputs[0]);t.links.new(sp.outputs['Z'],an.inputs[1]);nz=t.nodes.new('ShaderNodeTexNoise');nz.noise_dimensions='1D';nz.inputs['Scale'].default_value=9;nz.inputs['Detail'].default_value=6;t.links.new(an.outputs[0],nz.inputs['W'])
    r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=0;e[0].color=(.004,.003,.003,1);e[1].position=1;e[1].color=(.86,.83,.80,1)
    for pos,cc in((.47,(.004,.003,.003)),(.51,lin(outs)),(.66,lin(ins)),(.80,tuple(v*.10 for v in lin(outs))),(.85,(.80,.76,.73))): x=e.new(pos);x.color=(*cc,1)
    t.links.new(rt.outputs[0],r.inputs[0]);hs=t.nodes.new('ShaderNodeHueSaturation');mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.3;mr.inputs[2].default_value=.7;mr.inputs[3].default_value=.55;mr.inputs[4].default_value=1.25;t.links.new(nz.outputs[0],mr.inputs[0]);t.links.new(mr.outputs[0],hs.inputs['Value']);t.links.new(r.outputs[0],hs.inputs['Color']);t.links.new(hs.outputs[0],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.25;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.0;b.inputs['Coat IOR'].default_value=1.6;b.inputs['Subsurface Weight'].default_value=.08;return m
def tube(pts,r,m):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;s=c.splines.new('NURBS');s.points.add(len(pts)-1);s.use_endpoint_u=True
    for q,p in zip(s.points,pts):q.co=(*P(*p),1)
    c.materials.append(m);return link(bpy.data.objects.new('c',c))
dark=mat('dark','#3a1512',.5)
def mix(a,b,t):t=max(0,min(1,t));return tuple(x+(y-x)*t for x,y in zip(a,b))
# ---- lion at x=.95
X,Z=.95,-.55
LY,CRM,OR=lin('#e2942c'),lin('#fbe6c0'),lin('#8a3410')
def lc(x,y,z):
    x-=X;z-=Z
    m=max(0,1-((x/.40)**2+((y-2.02)/.36)**2))*(z>.35);ey=max(0,1-(((abs(x)-.33)/.26)**2+((y-2.47)/.26)**2))*(z>.3)
    ch=(1 if y<1.55 and abs(x)<.42 and z>.2 else 0);return max(m*2.2,ch,ey*.8)
hd=ell([(X,2.40,Z,.86,.80,.74),(X-.20,2.10,Z+.62,.30,.25,.27),(X+.20,2.10,Z+.62,.30,.25,.27),(X,1.90,Z+.55,.26,.18,.22),(X,2.36,Z+.62,.17,.32,.20),(X-.30,2.72,Z+.52,.24,.12,.14),(X+.30,2.72,Z+.52,.24,.12,.14),(X-.45,2.18,Z+.42,.28,.26,.24),(X+.45,2.18,Z+.42,.28,.26,.24)],smooth=9,name='lh')
paint(hd,lc,LY,CRM);hair(hd,9000,.085,16,(0,.0,-.035),.0042,weight=lambda x,y,z:(0 if ((abs(x-X)-.31)/.225)**2+((y-2.47)/.225)**2<1 and z-Z>.45 else 1 if z-Z>-.2 else .3))
bd=ell([(X,1.0,Z-.1,.82,1.0,.70),(X-.62,1.30,Z+.12,.28,.62,.28),(X+.62,1.30,Z+.12,.28,.62,.28)],vox=.05,name='lb');paint(bd,lc,LY,CRM);hair(bd,9000,.13,14,(0,0,-.06),.005)
mn=[]
for k in range(2):
    for i in range(15):
        a=i/15*2*math.pi+k*.2;R=(.93,1.04)[k];mn.append((X+math.sin(a)*R,2.36+math.cos(a)*R*.96,Z+(-.02,-.34)[k],.24,.24,.24))
m=ell(mn,vox=.06,name='mane',smooth=8);paint(m,lambda x,y,z:.25+.4*math.sin(x*9)*math.sin(y*8)+max(0,(2.0-y))*.5,lin('#c65a1a'),lin('#7a2c0c'),.35);hair(m,8000,.40,16,(0,.045,-.06),.006,.02,.45,seg=6)
for s in(-1,1):
    e=ell([(X+s*.66,3.08,Z+.10,.25,.27,.13)],name='ear');paint(e,lambda x,y,z:1 if z-Z>.17 else 0,LY,lin('#f0b68e'));hair(e,2200,.09,12,(0,0,.0),.0042)
em=eyemat('lion_eye','#c9731a','#5e2c08')
def eye(m,x,y,z,r,yaw,pitch=0): return sph(m,x,y,z,r,r*1.04,r*.86,(pitch,0,yaw))
def lid(m,x,y,z,r,yaw,drop):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,location=P(x,y,z));o=bpy.context.object;o.scale=(r*1.05,r*.93,r*1.09);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    import bmesh;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<r*(.62-drop)+.35*max(0,v.co.y)-.10*abs(v.co.x)/r*r],context='VERTS');bm.to_mesh(o.data);bm.free();o.rotation_euler=(0,0,yaw);bpy.ops.object.shade_smooth();o.data.materials.append(m)
    q=o.modifiers.new('t','SOLIDIFY');q.thickness=r*.07
skl=mat('lidl','#b8722a',.8,Subsurface_Weight=.2);skh=mat('lidh','#a8937f',.8,Subsurface_Weight=.2)
for s in(-1,1):
    eye(em,X+s*.31,2.47,Z+.60,.235,-.34+s*.03,.12)
    lid(skl,X+s*.31,2.47,Z+.60,.235,-.0,-.13)
nm=mat('nose','#4a211c',.28,Coat_Weight=.7);n=ell([(X-.075,2.29,Z+.86,.11,.085,.09),(X+.075,2.29,Z+.86,.11,.085,.09),(X,2.22,Z+.86,.075,.08,.075)],vox=.014,name='n',smooth=10);n.data.materials.append(nm)
tube([(X,2.19,Z+.93),(X,2.08,Z+.96)],.015,dark);tube([(X-.42,2.20,Z+.76),(X-.24,1.99,Z+.98),(X-.08,1.985,Z+.99),(X,2.08,Z+.96)],.017,dark);tube([(X+.42,2.20,Z+.76),(X+.24,1.99,Z+.98),(X+.08,1.985,Z+.99),(X,2.08,Z+.96)],.017,dark)
wh=mat('wh','#f5efe4',.4)
for s in(-1,1):
    for j in range(4): tube([(X+s*.30,2.10-j*.045,Z+.80),(X+s*.62,2.14-j*.09,Z+.92),(X+s*.92,2.10-j*.15,Z+.80)],.0035,wh)
# ---- hare at x=-.95
X2,Z2=-.80,.50;G,WHT=lin('#b5a08c'),lin('#fbf7f1')
def hc(x,y,z):
    x-=X2;z-=Z2;m=max(0,1-((x/.30)**2+((y-1.26)/.24)**2))*(z>.15);ey=max(0,1-(((abs(x)-.205)/.21)**2+((y-1.53)/.21)**2))*(z>.2);ch=1 if y<1.0 and abs(x)<.24 and z>.12 else 0;return max(m*2.5,ch,ey*1.1)
h=ell([(X2,1.48,Z2,.52,.48,.46),(X2-.11,1.27,Z2+.37,.17,.14,.15),(X2+.11,1.27,Z2+.37,.17,.14,.15),(X2,1.15,Z2+.33,.14,.10,.12),(X2,1.42,Z2+.36,.11,.20,.13),(X2-.30,1.33,Z2+.23,.18,.17,.18),(X2+.30,1.33,Z2+.23,.18,.17,.18)],vox=.025,smooth=9,name='hh');paint(h,hc,G,WHT)
hair(h,9000,.06,16,(0,0,-.02),.0030,.008,weight=lambda x,y,z:(0 if ((abs(x-X2)-.205)/.155)**2+((y-1.53)/.155)**2<1 and z-Z2>.25 else 1))
b=ell([(X2,.62,Z2-.02,.46,.58,.42),(X2-.36,.78,Z2+.14,.13,.30,.14),(X2+.36,.78,Z2+.14,.13,.30,.14)],vox=.035,name='hb');paint(b,hc,G,WHT);hair(b,8000,.085,14,(0,0,-.04),.0036)
pk=lin('#e8a49a')
for s,t in((-1,.20),(1,-.34)):
    pr=[]
    for j in range(7):
        q=j/6;pr.append((X2+s*(.20+.10*q)+(.0 if s<0 else .10*q*q),1.86+.80*q,Z2-.06-.05*q,.055+.085*math.sin(math.pi*(.15+.8*q)),.12,.050))
    e=ell(pr,vox=.022,name='he',smooth=5);paint(e,lambda x,y,z:1 if z-Z2>-.055-.05*(y-1.86)/.8+.030 and abs(x-X2-(-(.20+.10*(y-1.86)/.8) if x<X2 else .20+.10*(y-1.86)/.8+.10*((y-1.86)/.8)**2))<.055 else 0,G,pk);hair(e,4200,.038,12,(0,0,.012),.0028,.006)
hm=eyemat('hare_eye','#3f86c0','#123c66')
for s in(-1,1):
    eye(hm,X2+s*.20,1.53,Z2+.375,.158,.30+s*.03,.16)
    lid(skh,X2+s*.20,1.53,Z2+.375,.158,0,-.17)
pn=mat('pn','#d9776f',.3,Coat_Weight=.6,Subsurface_Weight=.3);o=ell([(X2-.03,1.375,Z2+.515,.045,.034,.035),(X2+.03,1.375,Z2+.515,.045,.034,.035),(X2,1.35,Z2+.515,.03,.032,.03)],vox=.008,name='n2',smooth=6);o.data.materials.append(pn)
tube([(X2,1.33,Z2+.56),(X2,1.265,Z2+.59)],.008,dark);tube([(X2-.21,1.32,Z2+.49),(X2-.09,1.205,Z2+.60),(X2,1.265,Z2+.59)],.009,dark);tube([(X2+.21,1.32,Z2+.49),(X2+.09,1.205,Z2+.60),(X2,1.265,Z2+.59)],.009,dark)
sph(mat('tooth','#fffaf0',.2,Subsurface_Weight=.2),X2,1.205,Z2+.575,.036,.045,.018)
for s in(-1,1):
    for j in range(4): tube([(X2+s*.15,1.28-j*.025,Z2+.47),(X2+s*.38,1.31-j*.06,Z2+.54),(X2+s*.58,1.27-j*.10,Z2+.44)],.0022,wh)
# scarf with knit
sc=mat('sc','#0f8d88',.85,Sheen_Weight=.6)
bpy.ops.mesh.primitive_torus_add(major_radius=.33,minor_radius=.10,major_segments=96,minor_segments=24,location=P(X2,1.04,Z2+.02));o=bpy.context.object;o.scale=(1,.95,.9);bpy.ops.object.shade_smooth();o.data.materials.append(sc)
t=sc.node_tree;wv=t.nodes.new('ShaderNodeTexWave');wv.inputs['Scale'].default_value=16;wv.inputs['Distortion'].default_value=1.2;bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.03;t.links.new(wv.outputs[1],bp.inputs['Height']);t.links.new(bp.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
o=ell([(X2+.17,.93,Z2+.36,.10,.09,.07),(X2+.20,.78,Z2+.39,.085,.12,.045),(X2+.22,.64,Z2+.40,.095,.10,.045)],vox=.02,name='kn');o.data.materials.append(sc)
# ---- ground, grass, trees, light
bpy.ops.mesh.primitive_plane_add(size=1);g=bpy.context.object;g.scale=(14,16,1);g.location=(0,5,0);bpy.ops.object.transform_apply(location=True,scale=True)
gm=mat('soil','#2f3d14',1);g.data.materials.append(gm);gb=mat('grass','#5f8a26',.45,Subsurface_Weight=.0);gb.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.0
t=gb.node_tree;hi=t.nodes.new('ShaderNodeHairInfo');r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*lin('#4c7a1c'),1);r.color_ramp.elements[1].color=(*lin('#a3b843'),1);t.links.new(hi.outputs['Random'],r.inputs[0]);t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']);g.data.materials.append(gb)
g.modifiers.new('g','PARTICLE_SYSTEM');p=g.particle_systems[0].settings;p.type='HAIR';p.count=16000;p.hair_length=.30;p.material=2;p.child_type='INTERPOLATED';p.rendered_child_count=10;p.child_radius=.2;p.roughness_1=.05;p.roughness_2=.06;p.roughness_endpoint=.10;p.root_radius=1;p.tip_radius=.1;p.radius_scale=.011;p.use_advanced_hair=True;p.factor_random=.05;p.length_random=.6
bark=mat('bark','#8a6242',.95);lf=mat('leaf','#5c8f2a',.5);lb=lf.node_tree.nodes['Principled BSDF'];lb.inputs['Subsurface Weight'].default_value=.0
me=bpy.data.meshes.new('l');me.from_pydata([(0,0,0),(-.5,.5,.1),(.5,.5,.1),(0,1.2,-.1)],[],[(0,2,1),(1,2,3)]);me.materials.append(lf);lo=bpy.data.objects.new('l',me);link(lo);lo.location=(0,-60,0)
for(x,y,k)in((-4.2,6.5,1.2),(4.6,7.2,1.4),(-1.2,11,1.3),(-8,12,1.7),(8.6,13,1.6),(2.6,15,1.5),(-5,17,1.7)):
    bpy.ops.mesh.primitive_cylinder_add(radius=.32*k,depth=5*k,location=(x,y,2.5*k));bpy.context.object.data.materials.append(bark)
    c=ell([(x+random.uniform(-1.5,1.5)*k,(4.3+random.uniform(-.8,1.3))*k,-y+random.uniform(-1,1)*k,1.25*k,1.0*k,1.2*k) for _ in range(6)],vox=.3,name='c',smooth=1);c.data.materials.append(mat('in','#26400f',1))
    c.modifiers.new('p','PARTICLE_SYSTEM');q=c.particle_systems[0].settings;q.type='HAIR';q.count=2600;q.render_type='OBJECT';q.instance_object=lo;q.particle_size=.30*k;q.size_random=.5;q.use_advanced_hair=True;q.use_rotations=True;q.rotation_factor_random=.5;q.phase_factor_random=2;q.hair_length=1
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;t=w.node_tree;bg=t.nodes['Background'];gr=t.nodes.new('ShaderNodeTexGradient');tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,math.pi/2,0);r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].color=(.75,.70,.50,1);e[0].position=.49;e[1].color=(.16,.36,.80,1);e[1].position=.68
bg.inputs[0].default_value=(.42,.66,1,1);bg.inputs[1].default_value=.95
hl=mat('hill','#7fa04a',1)
for x,y,r in((-14,38,13),(6,42,16),(24,36,12)):
    q=sph(hl,x,-3.2,-y,r,r*.42,r*.6)
cm=mat('cl','#ffffff',1,Emission_Strength=.5);cm.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.95,.9,1)
for x,z,k in((-9,10.5,1.),(7,12.5,1.3)):
    [sph(cm,x+i*1.5*k,z+.5*math.sin(i*2)*k,-40,1.6*k,1.2*k,1) for i in range(-2,3)]
def area(loc,tgt,e,size,c): l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=c;o=link(bpy.data.objects.new('a',l));o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler()
l=bpy.data.lights.new('s','SUN');l.energy=9;l.angle=.03;l.color=(1,.80,.52);o=link(bpy.data.objects.new('s',l));o.rotation_euler=(V((.62,-.62,-.55))).to_track_quat('-Z','Y').to_euler()
area((-3.6,-5,4.2),(0,0,1.6),520,2.6,(1,.93,.84));area((4,-4,2),(.5,0,1.8),130,3,(.75,.88,1))
c=bpy.data.cameras.new('c');co=link(bpy.data.objects.new('c',c));co.location=(-.05,-9.9,2.1);co.rotation_euler=(V((.10,0,1.95))-co.location).to_track_quat('-Z','Y').to_euler();c.lens=66;c.dof.use_dof=True;c.dof.focus_distance=8.75;c.dof.aperture_fstop=1.1;S.camera=co
S.render.engine='CYCLES';S.render.resolution_x=W;S.render.resolution_y=W*9//16;y=S.cycles;y.samples=SAMP;y.use_adaptive_sampling=True;y.adaptive_threshold=.03;y.use_denoising=True;y.max_bounces=6;y.transmission_bounces=2;S.cycles_curves.shape='RIBBONS'
S.view_settings.view_transform='AgX'
try:S.view_settings.look='AgX - Medium High Contrast'
except Exception as x:print(x)
S.view_settings.exposure=.45;S.render.filepath=OUT;S.render.image_settings.file_format='PNG';t0=time.time();bpy.ops.render.render(write_still=True);print('TIME',round(time.time()-t0),flush=True)
