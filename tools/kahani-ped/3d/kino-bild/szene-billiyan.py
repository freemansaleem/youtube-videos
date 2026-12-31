# Thumbnail "Do Billiyan aur Bandar": the monkey with the bitten roti and the astonished ginger cat. Uses tools, ground, trees and light of szene.py.
# python3 szene-billiyan.py <width> <samples> <out.png>
import os
_q=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'szene.py')).read();_a=_q.index('# ---- lion at');_b=_q.index('# ---- ground');_e1=_q.index('def eye(m');_e2=_q.index('skl=mat(')
exec(_q[:_a]);exec(_q[_e1:_e2])
MID=None;_two=twocol
def twocol(t,A,B,dim=1.):
    o=_two(t,A,B,dim)
    if MID: e=o.node.color_ramp.elements.new(.5);e.color=(*[v*dim for v in MID],1)
    return o
from math import sin,cos,pi,hypot
H=hypot
# ---- monkey
X,Y,Z=1.06,2.06,-.05;BR,CR=lin('#8a4a22'),lin('#ffdca8')
def mc(x,y,z):
    x-=X;y-=Y;z-=Z
    if z<.10: return .0
    e=min(H((abs(x)-.32)/.37,(y-.15)/.40),H(x/.62,(y+.34)/.42));return max(0,min(1,(1.06-e)*7))
h=ell([(X,Y,Z,.90,.83,.77),(X,Y-.33,Z+.50,.50,.35,.38),(X-.40,Y-.26,Z+.42,.33,.30,.30),(X+.40,Y-.26,Z+.42,.33,.30,.30),(X,Y-.60,Z+.42,.30,.15,.28)],vox=.033,smooth=8,name='mh');paint(h,mc,BR,CR)
EY=[(s*.31,.17) for s in(-1,1)]
hair(h,11000,.095,17,(0,0,-.02),.0042,.010,weight=lambda x,y,z:0 if min(H(abs(x-X)-.31,y-Y-.17)/.300,9)<1 and z-Z>.4 else (.0 if abs(x-X)<.36 and -.56<y-Y<-.02 and z-Z>.72 else .30 if mc(x,y,z)>.5 else 1))
for s in(-1,1):
    e=ell([(X+s*1.03,Y+.03,Z-.02,.31,.34,.13)],vox=.026,name='ear');paint(e,lambda x,y,z:1 if z>Z+.055 and H((x-X-s*1.05)/.21,(y-Y-.03)/.24)<1 else 0,BR,lin('#f2a988'));hair(e,3600,.065,12,(0,0,.0),.0036,.008)
pr=[]
for i in range(5):
    q=i-2
    for j in range(5): pr.append((X+q*(.050+.030*j),Y+.76+.030*j-.012*abs(q)*j,Z+.12+.02*(i%2)-.01*j,.075-.012*j,.07,.075-.011*j))
t=ell(pr,vox=.026,name='tuft');paint(t,lambda x,y,z:0,lin('#5e2d12'),BR);hair(t,1100,.24,12,(0,.0,.02),.0042,.03,.7)
em=eyemat('monkey_eye','#b8621c','#4a1f08');sk=mat('lid','#c98f5e',.8,Subsurface_Weight=.1)
for x,y in EY: eye(em,X+x,Y+y,Z+.62,.262,-.40+(.05 if x>0 else -.02),.20);lid(sk,X+x,Y+y,Z+.62,.262,0,-.05)
n=ell([(X,Y-.13,Z+.85,.15,.075,.07)],vox=.015,name='n');n.data.materials.append(mat('nose','#d99a72',.55,Subsurface_Weight=.2))
for s in(-1,1): sph(mat('nl','#4a2414',.6),X+s*.065,Y-.145,Z+.905,.028,.020,.018)
tube([(X-.40,Y-.27,Z+.76),(X-.30,Y-.38,Z+.86),(X-.12,Y-.475,Z+.92),(X+.06,Y-.47,Z+.92),(X+.26,Y-.37,Z+.875),(X+.42,Y-.20,Z+.76)],.019,dark);tube([(X+.36,Y-.17,Z+.80),(X+.43,Y-.19,Z+.755),(X+.47,Y-.26,Z+.72)],.013,dark)
br=mat('brow','#4a2410',.8,Sheen_Weight=.4)
tube([(X-.50,Y+.50,Z+.68),(X-.33,Y+.56,Z+.74),(X-.15,Y+.47,Z+.76)],.046,br);tube([(X+.15,Y+.56,Z+.75),(X+.33,Y+.68,Z+.71),(X+.52,Y+.60,Z+.64)],.046,br)
b=ell([(X,.35,Z-.12,.80,1.0,.62),(X-.62,.62,Z+.12,.25,.5,.27),(X+.62,.62,Z+.12,.25,.5,.27)],vox=.045,name='mb');paint(b,lambda x,y,z:1 if abs(x-X)<.42 and z>Z+.2 else 0,BR,CR);hair(b,8000,.12,14,(0,0,-.05),.0045)
sc=mat('sc','#4c1496',.8,Sheen_Weight=.6)
bpy.ops.mesh.primitive_torus_add(major_radius=.54,minor_radius=.14,major_segments=96,minor_segments=24,location=P(X,1.24,Z));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(sc)
t=sc.node_tree;tc=t.nodes.new('ShaderNodeTexCoord');wv=t.nodes.new('ShaderNodeTexWave');wv.wave_type='BANDS';wv.inputs['Scale'].default_value=3.2;r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';e=r.color_ramp.elements;e[0].color=(*lin('#4c1496'),1);e[1].position=.90;e[1].color=(*lin('#ffc22e'),1);t.links.new(tc.outputs['Object'],wv.inputs[0]);t.links.new(wv.outputs[1],r.inputs[0]);t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
# ---- roti with two bites
rx,ry,rz,R=X-.12,.98,Z+1.02,.60;import mathutils
pts=[];B=[(-.30,.52,.21),(-.02,.60,.20)]
for i in range(220):
    a=i/220*2*pi;q=R*(1+.015*sin(3*a+1)+.01*sin(7*a));x,y=q*cos(a),q*sin(a)
    for u,v,w in B:
        d=H(x-u,y-v)
        if d<w:
            l=H(x,y);ux,uy=-x/l,-y/l;p_=(x-u)*ux+(y-v)*uy;k=-p_+(p_*p_-d*d+w*w)**.5;x+=ux*k;y+=uy*k
    pts.append((x,y))
me2=bpy.data.meshes.new('roti');import bmesh;bm=bmesh.new();vs=[bm.verts.new((x,-.10*(1-(x*x+y*y)/R/R)*.5,y)) for x,y in pts];c=bm.verts.new((0,-.05,0));
for i in range(len(vs)): bm.faces.new((vs[i],vs[(i+1)%len(vs)],c))
bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if c in e.verts],cuts=6);bmesh.ops.triangulate(bm,faces=bm.faces);bm.to_mesh(me2);bm.free();ro=link(bpy.data.objects.new('roti',me2));ro.location=P(rx,ry,rz);ro.rotation_euler=(-.10,.12,.05)
m=ro.modifiers.new('s','SOLIDIFY');m.thickness=.05;m=ro.modifiers.new('b','BEVEL');m.width=.015;m.segments=3
rm=mat('roti','#e0a858',.75,Subsurface_Weight=.08);t=rm.node_tree;tc=t.nodes.new('ShaderNodeTexCoord');nz=t.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=6.5;nz.inputs['Detail'].default_value=5;r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.40;e[0].color=(*lin('#e2a658'),1);e[1].position=.72;e[1].color=(*lin('#5a2408'),1);x=e.new(.56);x.color=(*lin('#c47c30'),1)
t.links.new(tc.outputs['Object'],nz.inputs[0]);t.links.new(nz.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']);bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.04;t.links.new(nz.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']);ro.data.materials.append(rm)
for s in(-1,1):
    o=ell([(rx+s*.60,ry-.12,rz+.05,.21,.20,.19),(rx+s*.47,ry-.02,rz+.14,.09,.10,.08),(rx+s*.47,ry-.16,rz+.14,.09,.09,.08)],vox=.026,name='hand');paint(o,lambda x,y,z:1,BR,CR);hair(o,3000,.055,13,(0,0,-.01),.0036)
# ---- ginger cat
X,Y,Z=-1.12,1.20,.35;DK,CC=lin('#a83a08'),lin('#fff0d4');OR=lin('#f07c18')
def cc(x,y,z):
    x-=X;y-=Y;z-=Z;f=abs(x);v=.5
    if z>-.05: v=max(v,.5+.5*max(0,min(1,(-.05+f*.18-y)*8)))
    if z>-.2 and y>.20 and (f<.045 or abs(f-.17-.12*(y-.2))<.04): v=.08
    if f>.50 and (abs(y-.13-.12*(f-.5))<.035 or abs(y+.02-.12*(f-.5))<.035): v=.08
    return v
MID=OR
h=ell([(X,Y,Z,.78,.62,.60),(X-.13,Y-.20,Z+.52,.18,.135,.15),(X+.13,Y-.20,Z+.52,.18,.135,.15),(X,Y-.36,Z+.44,.17,.11,.16),(X-.48,Y-.20,Z+.18,.27,.22,.26),(X+.48,Y-.20,Z+.18,.27,.22,.26)],vox=.028,smooth=7,name='ch');paint(h,cc,DK,CC)
hair(h,11000,.085,17,(0,0,-.02),.0038,.009,weight=lambda x,y,z:0 if H(abs(x-X)-.30,y-Y-.07)/.235<1 and z-Z>.3 else (.35 if z-Z>.52 else 1))
for s in(-1,1):
    pr=[]
    for j in range(8):
        q=j/7;pr.append((X+s*(.46+.17*q),Y+.40+.52*q,Z-.05-.03*q,.27*(1-q)**.8+.030,.12,.10*(1-q*.6)))
    e=ell(pr,vox=.024,name='ear');paint(e,lambda x,y,z:(.08 if y>Y+.80 else 1 if (z-Z>.0 and abs(x-X-s*(.46+.17*(y-Y-.4)/.52))<.15*max(0,1-(y-Y-.4)/.52)**.8) else .5),DK,lin('#ffb0a8'));hair(e,4200,.055,13,(0,0,.01),.0032,.008)
ge=eyemat('cat_eye','#5fc43a','#14601c');sk2=mat('lid2','#d9701a',.8)
for s in(-1,1): eye(ge,X+s*.30,Y+.07,Z+.47,.232,.36+s*.03,-.22);lid(sk2,X+s*.30,Y+.07,Z+.47,.232,0,-.36)
n=ell([(X-.03,Y-.10,Z+.68,.055,.042,.04),(X+.03,Y-.10,Z+.68,.055,.042,.04),(X,Y-.13,Z+.68,.035,.035,.035)],vox=.010,name='cn');n.data.materials.append(mat('pn','#e0604e',.3,Coat_Weight=.7))
sph(mat('mund','#3a0a14',.5),X,Y-.38,Z+.60,.115,.135,.07);sph(mat('zunge','#f0606c',.35),X,Y-.43,Z+.635,.075,.06,.045)
wh=mat('wh','#fff8ea',.4);bw=mat('bw','#7c2a06',.8)
for s in(-1,1):
    for j in range(3): tube([(X+s*.24,Y-.17-j*.05,Z+.60),(X+s*.58,Y-.13-j*.09,Z+.68),(X+s*.92,Y-.15-j*.14,Z+.56)],.0065,wh)
    tube([(X+s*.15,Y+.47,Z+.52),(X+s*.29,Y+.495,Z+.51),(X+s*.43,Y+.40,Z+.46)],.030,bw)
    for j in range(3): tube([(X+s*(.44+.055*j),Y+.25-.055*j,Z+.60-.03*j),(X+s*(.55+.075*j),Y+.35-.075*j,Z+.60-.04*j)],.014,dark)
b=ell([(X,.05,Z-.10,.52,.75,.46)],vox=.04,name='cb');paint(b,lambda x,y,z:1 if abs(x-X)<.27 and z>Z+.1 else .5+.42*(-1 if sin(y*22)>.5 else 0),DK,CC);hair(b,6000,.09,14,(0,0,-.04),.0040)
gs=mat('gs','#1f9a48',.8,Sheen_Weight=.5)
bpy.ops.mesh.primitive_torus_add(major_radius=.36,minor_radius=.10,major_segments=80,minor_segments=20,location=P(X,.60,Z+.02));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(gs)
MID=None
_g=_q[_b:].replace("co.location=(-.05,-9.9,2.1);co.rotation_euler=(V((.10,0,1.95))","co.location=(-.05,-9.9,1.95);co.rotation_euler=(V((.0,0,1.90))").replace("c.lens=66","c.lens=68").replace("focus_distance=8.75","focus_distance=9.1").replace("exposure=.45","exposure=.55").replace("mat('hill','#7fa04a',1)","mat('hill','#f5c400',1)").replace("x,-3.2,-y,r,r*.42","x,-2.6,-y,r,r*.46")
exec(_g)
