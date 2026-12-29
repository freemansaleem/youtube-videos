# Thumbnail "Neela Siyar": the blue jackal with his marigold crown. Uses tools, ground, trees and light of szene.py.
# python3 szene-neela-siyar.py <width> <samples> <out.png>
import os
_q=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'szene.py')).read();_a=_q.index('# ---- lion at');_b=_q.index('# ---- ground');_e1=_q.index('def eye(m');_e2=_q.index('skl=mat(')
exec(_q[:_a]);exec(_q[_e1:_e2])
X,Y,Z=.98,1.72,0.
BLU,LGT,DKB=lin('#0b3fe0'),lin('#7db4ff'),lin('#06167a')
def jc(x,y,z):
    x-=X;y-=Y;z-=Z;f=abs(x);m=max(0,min(1,(-.16+f*.16-y)*6))*(z>-.05);ey=max(0,1-(((f-.36)/.33)**2+((y-.14)/.33)**2))*(z>.3);return max(m,ey*.55,.05)
h=ell([(X,Y,Z,.95,.82,.78),(X-.62,Y-.24,Z+.18,.36,.30,.34),(X+.62,Y-.24,Z+.18,.36,.30,.34),(X,Y-.20,Z+.72,.34,.24,.34),(X-.15,Y-.27,Z+.84,.19,.15,.19),(X+.15,Y-.27,Z+.84,.19,.15,.19),(X,Y-.52,Z+.56,.26,.14,.26),(X,Y+.05,Z+.62,.17,.22,.20)],vox=.033,smooth=8,name='jh');paint(h,jc,BLU,LGT)
hair(h,11000,.10,17,(0,0,-.03),.0042,.010,weight=lambda x,y,z:(0 if ((abs(x-X)-.36)/.262)**2+((y-Y-.13)/.262)**2<1 and z-Z>.4 else .0 if (abs(x-X)<.22 and -.60<y-Y<-.36 and z-Z>.74) else .35 if z-Z>.62 else 1))
for s in(-1,1): # cheek tufts, ears
    c=ell([(X+s*(.82+.08*j),Y-.28-.05*j,Z+.12,.16-.035*j,.13-.03*j,.13-.03*j) for j in range(4)],vox=.03,name='tuft');paint(c,lambda x,y,z:1,BLU,LGT);hair(c,2200,.11,13,(s*.04,0,-.03),.0042,.012)
    pr=[]
    for j in range(8):
        q=j/7;pr.append((X+s*(.56+.20*q),Y+.55+.98*q,Z-.06-.04*q,.33*(1-q)**.75+.035,.16,.105*(1-q*.6)))
    e=ell(pr,vox=.026,name='ear',smooth=6);paint(e,lambda x,y,z:(0 if y>Y+1.28 else 1 if (z-Z>.0 and abs(x-X-s*(.56+.20*(y-Y-.55)/.98))<.19*(1-(y-Y-.55)/.98)**.8) else .15),BLU,lin('#a9cbff'));hair(e,5200,.060,13,(0,0,.01),.0034,.008)
em=eyemat('jackal_eye','#58c23a','#14601c');sk=mat('lid','#1746c4',.8,Subsurface_Weight=.1)
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'szene.py')).read()
for s in(-1,1):
    eye(em,X+s*.36,Y+.13,Z+.62,.285,-.16+s*.05,.02);lid(sk,X+s*.36,Y+.13,Z+.62,.285,0,-.22)
nm=mat('nose','#1a1118',.22,Coat_Weight=.8);n=ell([(X-.07,Y-.02,Z+1.06,.12,.095,.09),(X+.07,Y-.02,Z+1.06,.12,.095,.09),(X,Y-.08,Z+1.06,.08,.08,.075)],vox=.015,name='n',smooth=10);n.data.materials.append(nm)
md=mat('mund','#3a0a14',.5);tg=mat('zunge','#f0606c',.35,Subsurface_Weight=.2)
sph(md,X,Y-.46,Z+.90,.235,.165,.12);sph(tg,X,Y-.53,Z+.95,.150,.080,.085);tube([(X-.33,Y-.28,Z+.97),(X-.24,Y-.39,Z+1.06),(X-.09,Y-.355,Z+1.10),(X,Y-.31,Z+1.10),(X+.09,Y-.355,Z+1.10),(X+.24,Y-.39,Z+1.06),(X+.33,Y-.28,Z+.97)],.019,dark)
br=mat('brow','#07104f',.8,Sheen_Weight=.4)
for s in(-1,1): tube([(X+s*.20,Y+.50,Z+.72),(X+s*.36,Y+.555,Z+.73),(X+s*.54,Y+.47,Z+.68)],.044,br)
# body and scarf
b=ell([(X,.20,Z-.12,.72,1.0,.62),(X-.55,.45,Z+.05,.22,.5,.24),(X+.55,.45,Z+.05,.22,.5,.24)],vox=.045,name='jb');paint(b,lambda x,y,z:1 if abs(x-X)<.4 and z>Z+.2 else 0,BLU,LGT);hair(b,8000,.12,14,(0,0,-.05),.0045)
sc=mat('sc','#e0302a',.8,Sheen_Weight=.5)
bpy.ops.mesh.primitive_torus_add(major_radius=.50,minor_radius=.15,major_segments=96,minor_segments=24,location=P(X,.92,Z));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(sc)
# marigold crown
pm=[mat('mg%d'%i,c,.55,Subsurface_Weight=.12) for i,c in enumerate(('#ff7a00','#ffbe0a','#ea3f0c'))];gr=mat('blatt','#3f9a2c',.5)
bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,location=(0,-60,0));pe=bpy.context.object;pe.scale=(.058,.040,.020);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);bpy.ops.object.shade_smooth();me0=pe.data;MS=[]
for m in pm: q=me0.copy();q.materials.append(m);MS.append(q)
from mathutils import Matrix
for i in range(17):
    a=i/17*2*math.pi;c=V(P(X+math.sin(a)*.64,Y+.84+.05*math.sin(i*2.3)-.06*math.cos(a),Z+.04+math.cos(a)*.50));N=V(P(math.sin(a)*1.0,.55,math.cos(a)*1.0)).normalized();R=N.to_track_quat('Z','Y').to_matrix().to_4x4()
    for j in range(46):
        r=.022*math.sqrt(j);t=j*2.39996;hh=.075*(1-(r/.16)**2);M=Matrix.Translation(c)@R@Matrix.Translation((r*math.cos(t),r*math.sin(t),hh))@Matrix.Rotation(t,4,'Z')@Matrix.Rotation(-.9+r*4,4,'Y')
        o=link(bpy.data.objects.new('p',MS[i%3]));o.matrix_world=M
    lf0=sph(gr,X+math.sin(a+.18)*.70,Y+.74,Z+.04+math.cos(a+.18)*.55,.05,.028,.12,(0,0,-a+.9))
_g=_q[_b:].replace("co.location=(-.05,-9.9,2.1);co.rotation_euler=(V((.10,0,1.95))","co.location=(-.05,-9.9,1.95);co.rotation_euler=(V((.05,0,1.98))").replace("c.lens=66","c.lens=68").replace("focus_distance=8.75","focus_distance=9.15").replace("exposure=.45","exposure=.55")
exec(_g)
