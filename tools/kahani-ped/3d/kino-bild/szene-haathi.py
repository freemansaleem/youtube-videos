# Thumbnail "Haathi aur Chuhe": the big elephant smiles at the tiny mouse girl who stands on his trunk. Uses tools, ground, trees and light of szene.py.
# python3 szene-haathi.py <width> <samples> <out.png>
import os
_q=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'szene.py')).read();_a=_q.index('# ---- lion at');_b=_q.index('# ---- ground');_e1=_q.index('def eye(m');_e2=_q.index('skl=mat(')
exec(_q[:_a]);exec(_q[_e1:_e2])
from math import sin,cos,pi,hypot as H
import bmesh
# ---- elephant
X,Y,Z=1.02,1.92,-.10;BL,PK=lin('#86a8d2'),lin('#ff9aa6');LB=lin('#c3d8f2')
def ec(x,y,z):
    x-=X;y-=Y;z-=Z;d=H(abs(x)-.70,(y+.30)*1.2)/.27
    return .75*(1-d*d) if z>.2 and d<1 else 0
h=ell([(X,Y,Z,.99,.88,.82),(X-.27,Y+.52,Z+.06,.44,.36,.42),(X+.27,Y+.52,Z+.06,.44,.36,.42),(X,Y-.50,Z+.36,.52,.32,.38),(X-.55,Y-.24,Z+.34,.34,.32,.34),(X+.55,Y-.24,Z+.34,.34,.32,.34),(X,Y-.05,Z+.60,.34,.36,.32)],vox=.034,smooth=10,name='eh');paint(h,ec,BL,PK,.16)
EY=[(s*.42,.10) for s in(-1,1)]
SH=dict(child=17,droop=(0,0,-.008),rad=.0040,rnd=.006,clump=.1)
hair(h,13000,.038,weight=lambda x,y,z:0 if H(abs(x-X)-.42,y-Y-.10)/.27<1 and z-Z>.35 else 1,**SH)
for s in(-1,1):
    pr=[(X+s*(1.38+.10*cos(a)*1.9),Y+.10+.30*sin(a),Z-.16-.05*cos(a),.50,.52,.10) for a in(0,1.05,2.1,3.14,4.2,5.25)]+[(X+s*1.0,Y+.05,Z-.08,.25,.40,.14)]
    e=ell(pr,vox=.032,name='ear');paint(e,lambda x,y,z:1 if z>Z-.12 and H((x-X-s*1.42)/.52,(y-Y-.10)/.60)<1 else 0,BL,PK,.14);hair(e,7000,.036,**SH)
# trunk towards the mouse
TP=[(1.02,1.92,.62),(.88,1.55,1.05),(.58,1.14,1.26),(.12,.84,1.28),(-.40,.70,1.20),(-.92,.66,1.10),(-1.42,.72,1.02),(-1.84,.90,.96)]
def cat(P_,u):
    n=len(P_)-1;i=min(n-1,int(u*n));f=u*n-i;a,b,c,d=P_[max(0,i-1)],P_[i],P_[i+1],P_[min(n,i+2)]
    return tuple(.5*(2*q+(r-p)*f+(2*p-5*q+4*r-s)*f*f+(3*q-p-3*r+s)*f**3) for p,q,r,s in zip(a,b,c,d))
pr=[]
for j in range(46):
    u=j/45;x,y,z=cat(TP,u);r=.275-.125*u+.03*sin(pi*min(1,u*1.3))+.012*sin(j*2.1);pr.append((x,y,z,r,r,r))
t=ell(pr,vox=.030,smooth=3,name='trunk');paint(t,lambda x,y,z:0,BL,PK,.16);hair(t,9000,.030,**SH)
em=eyemat('elefant_eye','#a5561c','#3f1c08');sk=mat('lid','#86a6cc',.8,Subsurface_Weight=.1)
for x,y in EY: eye(em,X+x,Y+y,Z+.66,.285,-.42+(.07 if x>0 else -.02),.26);lid(sk,X+x,Y+y,Z+.66,.285,0,-.10)
br=mat('brow','#1f3f86',.8,Sheen_Weight=.4)
tube([(X-.66,Y+.44,Z+.70),(X-.44,Y+.545,Z+.77),(X-.22,Y+.52,Z+.82)],.040,br);tube([(X+.22,Y+.54,Z+.82),(X+.44,Y+.585,Z+.77),(X+.66,Y+.47,Z+.70)],.040,br)
# open smile, seen on the right of the trunk, and small tusks
md=mat('mund','#3a0a14',.5);tg=mat('zunge','#f0606c',.35,Subsurface_Weight=.2)
sph(md,X+.17,Y-.56,Z+.70,.30,.19,.12);sph(tg,X+.25,Y-.665,Z+.765,.14,.065,.05);tube([(X-.34,Y-.42,Z+.70),(X-.1,Y-.47,Z+.80),(X+.16,Y-.47,Z+.83),(X+.36,Y-.44,Z+.79),(X+.52,Y-.34,Z+.72)],.020,dark)
iv=mat('ivory','#fff3da',.25,Coat_Weight=.5)
tube([(X+.52,Y-.42,Z+.62),(X+.57,Y-.53,Z+.80),(X+.60,Y-.50,Z+.95)],.062,iv);sph(iv,X+.60,Y-.50,Z+.95,.062)
# forehead cloth: flat shapes projected on the head
def tuch(w,hh,y0,off,m,sub=26):
    me=bpy.data.meshes.new('tu');bm=bmesh.new();vs=[]
    for j in range(sub+1):
        v=j/sub;wd=w*(.10+.90*min(1,(v*1.25)**.8))
        vs.append([bm.verts.new((X+(i/sub*2-1)*wd,-(Z+1.6),y0+v*hh-(1-abs(i/sub*2-1))*.05*(1-v))) for i in range(sub+1)])
    for j in range(sub):
        for i in range(sub): bm.faces.new((vs[j][i],vs[j][i+1],vs[j+1][i+1],vs[j+1][i]))
    bm.to_mesh(me);bm.free();o=link(bpy.data.objects.new('tu',me));q=o.modifiers.new('w','SHRINKWRAP');q.target=h;q.wrap_method='PROJECT';q.use_project_y=True;q.use_positive_direction=True;q.use_negative_direction=False;q.offset=off;q.wrap_mode='ABOVE_SURFACE'
    q=o.modifiers.new('sm','SMOOTH');q.factor=.5;q.iterations=6;q=o.modifiers.new('so','SOLIDIFY');q.thickness=.03;me.materials.append(m);[setattr(p,'use_smooth',True) for p in me.polygons];return o
au=mat('gold','#ffb81c',.22,Metallic=.85,Coat_Weight=.4);ro=mat('rot','#d8122e',.75,Sheen_Weight=.5)
h.modifiers.move(0,0);tuch(.37,.52,Y+.33,.060,au);tuch(.31,.44,Y+.375,.085,ro)
def auf(x,y):
    dg=bpy.context.evaluated_depsgraph_get();ok,l,n,i=h.ray_cast(V((x,-5,y)),V((0,1,0)));return -l.y if ok else Z+.8
gr=mat('gruen','#10a894',.08,Coat_Weight=1);pe=mat('perle','#fff4dc',.2,Coat_Weight=.8)
for dx,dy,r,m in((0,.56,.078,gr),(0,.36,.055,au),(-.13,.66,.040,pe),(.13,.66,.040,pe),(-.22,.77,.040,pe),(.22,.77,.040,pe),(0,.72,.045,au),(-.09,.49,.032,pe),(.09,.49,.032,pe)): sph(m,X+dx,Y+dy,auf(X+dx,Y+dy)+.10,r,r,r*.7)
pr=[]
for i in range(5):
    q=i-2
    for j in range(5): pr.append((X+q*(.052+.034*j),Y+.84+.036*j-.012*abs(q)*j,Z+.06+.02*(i%2)-.01*j,.078-.012*j,.07,.075-.011*j))
t=ell(pr,vox=.026,name='tuft');paint(t,lambda x,y,z:0,lin('#1f4596'),BL);hair(t,1100,.20,12,(0,.0,.02),.0042,.03,.7)
b=ell([(X,.30,Z-.12,1.05,.95,.80),(X-.80,.62,Z+.10,.30,.5,.30),(X+.80,.62,Z+.10,.30,.5,.30)],vox=.05,name='eb');paint(b,lambda x,y,z:1 if abs(x-X)<.55 and z>Z+.2 else 0,BL,LB,.16);hair(b,11000,.045,**SH)
bpy.ops.mesh.primitive_torus_add(major_radius=.70,minor_radius=.065,major_segments=96,minor_segments=20,location=P(X,1.12,Z));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(ro)
# ---- mouse girl on the trunk
X,Y,Z=-1.42,1.60,1.10;FA,CR=lin('#c98a4a'),lin('#fff1dc')
def mc(x,y,z):
    x-=X;y-=Y;z-=Z
    return max(0,min(1,(-.05+abs(x)*.25-y)*12)) if z>.02 else 0
h2=ell([(X,Y,Z,.44,.385,.37),(X,Y-.095,Z+.33,.145,.115,.18),(X,Y-.20,Z+.26,.10,.06,.10),(X-.26,Y-.13,Z+.12,.17,.15,.17),(X+.26,Y-.13,Z+.12,.17,.15,.17)],vox=.018,smooth=8,name='mh');paint(h2,mc,FA,CR)
hair(h2,11000,.050,16,(0,0,-.012),.0024,.005,weight=lambda x,y,z:0 if H(abs(x-X)-.175,y-Y-.055)/.142<1 and z-Z>.18 else (.0 if abs(x-X)<.09 and y-Y<-.14 and z-Z>.30 else .4 if z-Z>.36 else 1))
for s in(-1,1):
    e=ell([(X+s*.40+.03*cos(a),Y+.40+.03*sin(a),Z-.05,.235,.24,.045) for a in(0,2.1,4.2)]+[(X+s*.30,Y+.25,Z-.03,.10,.10,.05)],vox=.017,name='ear');paint(e,lambda x,y,z:1 if z>Z-.035 and H(x-X-s*.40,y-Y-.41)<.185 else 0,FA,lin('#ff9db0'));hair(e,4600,.030,13,(0,0,.006),.0022,.005)
me_=eyemat('maus_eye','#3fae5e','#0f5a34');s2=mat('lid2','#b87c42',.8)
for s in(-1,1): eye(me_,X+s*.175,Y+.055,Z+.285,.140,.40+s*.03,-.22);lid(s2,X+s*.175,Y+.055,Z+.285,.140,0,-.20)
sph(mat('pn','#f2607e',.2,Coat_Weight=.9),X,Y-.055,Z+.515,.050,.040,.036)
sph(md,X,Y-.205,Z+.395,.085,.075,.05);sph(tg,X,Y-.235,Z+.42,.052,.034,.035);tube([(X-.125,Y-.135,Z+.42),(X-.06,Y-.172,Z+.455),(X,Y-.160,Z+.47),(X+.06,Y-.172,Z+.455),(X+.125,Y-.135,Z+.42)],.0085,dark)
zn=mat('zahn','#fffdf6',.15,Coat_Weight=.6)
for s in(-1,1): sph(zn,X+s*.021,Y-.190,Z+.462,.020,.030,.010)
wh=mat('wh','#fff8ea',.4);bw=mat('bw','#6a3a14',.8)
for s in(-1,1):
    for j in range(3): tube([(X+s*.13,Y-.085-j*.03,Z+.44),(X+s*.34,Y-.06-j*.055,Z+.50),(X+s*.52,Y-.07-j*.085,Z+.42)],.0038,wh)
    tube([(X+s*.09,Y+.275,Z+.315),(X+s*.18,Y+.295,Z+.305),(X+s*.27,Y+.245,Z+.27)],.017,bw)
    for j in range(3): tube([(X+s*(.265+.035*j),Y+.165-.035*j,Z+.35-.02*j),(X+s*(.33+.048*j),Y+.225-.048*j,Z+.35-.03*j)],.008,dark)
# body, arms (one waves), skirt, beads, flower
b=ell([(X,1.10,Z-.02,.25,.30,.22)],vox=.02,name='mb');paint(b,lambda x,y,z:1 if abs(x-X)<.15 and z>Z+.05 else 0,FA,CR);hair(b,4200,.05,14,(0,0,-.02),.0026)
for s,pt in((-1,[(-.20,1.24,.05),(-.33,1.33,.12),(-.45,1.50,.16)]),(1,[(.20,1.24,.05),(.34,1.20,.14),(.48,1.30,.20)])):
    pr=[]
    for a,c in zip(pt,pt[1:]):
        for j in range(7):
            f=j/6;pr.append((X+a[0]+(c[0]-a[0])*f,a[1]+(c[1]-a[1])*f,Z+a[2]+(c[2]-a[2])*f,.068,.068,.068))
    o=ell(pr,vox=.017,name='arm');paint(o,lambda x,y,z:0,FA,CR);hair(o,2400,.035,13,(0,0,-.005),.0024)
    q=pt[-1];o=ell([(X+q[0]+s*.02,q[1]+.03,Z+q[2]+.01,.088,.09,.075)]+[(X+q[0]+s*.02+.05*k,q[1]+.11-.02*abs(k),Z+q[2]+.02,.027,.042,.027) for k in(-1,0,1)],vox=.012,name='hand',smooth=4);o.data.materials.append(mat('pfote','#f7a99c',.6,Subsurface_Weight=.2))
rk=mat('rock','#d00068',.7,Sheen_Weight=.5);me=bpy.data.meshes.new('rock');bm=bmesh.new();R=[]
for j in range(13):
    u=j/12;R.append([bm.verts.new((X+(.27+.21*u**1.2)*(1+.07*u*sin(13*a))*cos(a),-(Z-.02)-(.25+.19*u**1.2)*(1+.07*u*sin(13*a))*sin(a),1.10-.27*u)) for a in[i/130*2*pi for i in range(130)]])
for j in range(12):
    for i in range(130): bm.faces.new((R[j][i],R[j][(i+1)%130],R[j+1][(i+1)%130],R[j+1][i]))
bm.to_mesh(me);bm.free();o=link(bpy.data.objects.new('rock',me));o.modifiers.new('s','SOLIDIFY').thickness=.012;me.materials.append(rk);[setattr(p,'use_smooth',True) for p in me.polygons]
for j,(v,n,k) in enumerate(((.45,13,0),(.78,15,.5))):
    for i in range(n):
        a=(i+k)/n*2*pi
        if sin(a)<-.2: continue
        f=(1+.07*v*sin(13*a));sph(au,X+(.28+.21*v**1.2)*f*cos(a),1.10-.27*v,Z-.02+(.26+.19*v**1.2)*f*sin(a),.021,.021,.012)
bpy.ops.mesh.primitive_torus_add(major_radius=.47,minor_radius=.016,location=P(X,.835,Z-.02));o=bpy.context.object;o.scale=(1,.92,1);o.data.materials.append(au);bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_torus_add(major_radius=.262,minor_radius=.024,location=P(X,1.10,Z-.02));o=bpy.context.object;o.scale=(1,.92,1);o.data.materials.append(au);bpy.ops.object.shade_smooth()
og=mat('orange','#ff4a1c',.25,Coat_Weight=.7)
for i in range(13): a=(i/12-.5)*2.7;sph([au,og][i%2],X+.20*sin(a),1.275-.05*cos(a),Z+.0+.215*cos(a),.026)
for i in range(5): a=i*1.2566;sph(og,X+.27+.075*sin(a),Y+.335+.075*cos(a),Z+.235,.050,.078,.026,(0,a,0))
sph(au,X+.27,Y+.335,Z+.26,.045,.045,.035)
_g=_q[_b:].replace("co.location=(-.05,-9.9,2.1);co.rotation_euler=(V((.10,0,1.95))","co.location=(-.05,-9.9,1.95);co.rotation_euler=(V((-.02,0,1.86))").replace("c.lens=66","c.lens=68").replace("focus_distance=8.75","focus_distance=9.0").replace("aperture_fstop=1.1","aperture_fstop=1.5").replace("exposure=.45","exposure=.55").replace("mat('hill','#7fa04a',1)","mat('hill','#9ccf3a',1)")
_i=_g.index('for(x,y,k)in(');_j=_g.index('):',_i);_g=_g[:_i]+'for(x,y,k)in((-10.5,17,1.5),(9.5,15,1.7),(13,27,1.5),(5.0,27,1.3),(-15,24,1.8),(16,22,1.8)'+_g[_j:]
_g=_g.replace('(.42,.66,1,1);bg.inputs[1].default_value=.95','(.30,.62,1,1);bg.inputs[1].default_value=1.05')
exec(_g)
