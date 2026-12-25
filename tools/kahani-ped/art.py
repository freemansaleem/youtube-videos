import cairocffi as C,math,random,json,pangocffi,pangocairocffi as PC
W,H=1920,1080;pi=math.pi;sin,cos=math.sin,math.cos
INK=(.13,.10,.16);CR=(1,.94,.80);RED=(.86,.24,.16);OC=(.96,.66,.17);TE=(.07,.47,.44);IND=(.12,.24,.45);LEAF=(.18,.52,.27);LEAF2=(.35,.65,.25);PUR=(.36,.13,.42);BRN=(.56,.29,.14);BRN2=(.40,.20,.11);TAN=(.98,.80,.58);WH=(1,1,1)
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def eo(x): x=cl(x);return 1-(1-x)**3
def ss(x): x=cl(x);return x*x*(3-2*x)
def back(x): x=cl(x);return 1+2.4*(x-1)**3+1.4*(x-1)**2
def col(c,k,a=1): c.set_source_rgba(*k,a)
def ell(c,x,y,a,b,r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(a,b);c.new_sub_path();c.arc(0,0,1,0,2*pi);c.restore()
def fe(c,x,y,a,b,k,r=0,al=1): col(c,k,al);ell(c,x,y,a,b,r);c.fill()
def line(c,P,w,k,al=1):
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(w);col(c,k,al);c.move_to(*P[0])
    if len(P)==4 : c.curve_to(*P[1],*P[2],*P[3])
    else: [c.line_to(*p) for p in P[1:]]
    c.stroke()
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
def leaf(c,x,y,s,r,k,v=None):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);col(c,k);c.move_to(0,0);c.curve_to(.45,-.35,.4,-.85,0,-1.15);c.curve_to(-.4,-.85,-.45,-.35,0,0);c.fill()
    if v:
        c.set_line_width(.05);col(c,v);c.move_to(0,.12);c.line_to(0,-.95)
        for y0 in(-.25,-.5,-.72): c.move_to(0,y0);c.line_to(.2,y0-.16);c.move_to(0,y0);c.line_to(-.2,y0-.16)
        c.stroke()
    c.restore()
def dashes(c,x,y,a,b,r,k,n,w=4,L=12):
    "ring of folk-style dashes"
    col(c,k);c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.save();c.translate(x,y);c.rotate(r)
    for i in range(n):
        t=i*2*pi/n;px,py=a*cos(t),b*sin(t);dx,dy=-a*sin(t),b*cos(t);d=math.hypot(dx,dy) or 1
        c.move_to(px-dx/d*L/2,py-dy/d*L/2);c.line_to(px+dx/d*L/2,py+dy/d*L/2)
    c.stroke();c.restore()
def text(c,s,x,y,z,k,fam='Khand',wt=700,al='c',a=1.):
    l=PC.create_layout(c);f=pangocffi.FontDescription();f.family=fam;f.weight=wt;f.set_absolute_size(int(z*1024));l.font_description=f;l.text=s
    w=l.get_size()[0]/1024;b=l.get_baseline()/1024
    if al=='c':x-=w/2
    col(c,k,a);c.move_to(x,y-b);PC.show_layout(c,l);return w
def eye(c,x,y,r,bl,lx=0,ly=0,sad=0):
    if bl>.6: line(c,[(x-r*.8,y),(x-r*.3,y+r*.45),(x+r*.3,y+r*.45),(x+r*.8,y)],r*.28,INK);return
    fe(c,x,y,r,r*1.12*(1-bl*.8),WH);fe(c,x+lx*r*.35,y+ly*r*.35,r*.62,r*.68*(1-bl*.8),INK);fe(c,x+lx*r*.35-r*.2,y+ly*r*.35-r*.25,r*.2,r*.2,WH)
def monkey(c,x,y,s=1,mouth=0,bl=0,aL=.5,aR=.5,mood='happy',lx=0,ly=0,rot=0,tail=0,legs='sit',item=None,flip=1):
    """origin = seat. aL/aR arm angle: 0 down, 1.57 out, 3 up"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*flip,s)
    sw=sin(tail)*22
    line(c,[(-30,-20),(-130,40+sw),(-165,-90+sw),(-95+sw,-105)],17,BRN2);
    for sx in(-1,1):
        if legs=='sit': line(c,[(sx*34,-24),(sx*88,-30),(sx*84,20),(sx*62,34)],28,BRN2);fe(c,sx*64,38,27,15,TAN)
        else: line(c,[(sx*28,-24),(sx*60,10),(sx*70,40),(sx*100,58)],28,BRN2);fe(c,sx*106,60,24,15,TAN)
    fe(c,0,-82,62,76,BRN);dashes(c,0,-82,52,66,0,OC,20,4,10);fe(c,0,-74,38,52,TAN)
    for sx,a in((-1,aL),(1,aR)):
        x0,y0=sx*46,-122;ex,ey=x0+sx*sin(a)*50,y0+cos(a)*50;hx,hy=ex+sx*sin(a+.45)*46,ey+cos(a+.45)*46
        line(c,[(x0,y0),(ex,ey),(hx,hy)],24,BRN);fe(c,hx,hy,17,17,TAN)
        if item and sx==1: jam(c,hx,hy-18,1.1)
    # head
    hy=-206
    for sx in(-1,1): fe(c,sx*72,hy+4,27,30,BRN);fe(c,sx*72,hy+4,16,19,TAN)
    fe(c,0,hy,72,68,BRN)
    line(c,[(-6,hy-62),(-14,hy-92),(4,hy-96),(12,hy-84)],11,BRN2);line(c,[(6,hy-62),(10,hy-84),(24,hy-88),(32,hy-76)],9,BRN2)
    for sx in(-1,1): fe(c,sx*25,hy-6,33,36,TAN)
    fe(c,0,hy+28,48,34,TAN)
    for i in(-1,0,1): fe(c,i*17,hy-50,4,4,OC)
    for sx in(-1,1): eye(c,sx*25,hy-6,15,bl,lx,ly)
    for sx in(-1,1):
        if mood=='scared': line(c,[(sx*12,hy-38),(sx*40,hy-28)],6,BRN2)
        elif mood=='cross': line(c,[(sx*12,hy-26),(sx*42,hy-36)],6,BRN2)
        elif mood=='think': line(c,[(sx*12,hy-34-(6 if sx>0 else 0)),(sx*40,hy-34-(10 if sx>0 else 0))],6,BRN2)
        else: line(c,[(sx*14,hy-34),(sx*22,hy-40),(sx*32,hy-40),(sx*40,hy-32)],6,BRN2)
        fe(c,sx*46,hy+20,10,7,RED,0,.35)
    for sx in(-1,1): fe(c,sx*6,hy+16,3.5,3,BRN2)
    if mouth>.12: fe(c,0,hy+38,17+5*mouth,4+16*mouth,INK);fe(c,0,hy+38+9*mouth,10,6*mouth,RED)
    elif mood in('scared','cross'): line(c,[(-14,hy+42),(-6,hy+34),(6,hy+34),(14,hy+42)],5,INK)
    else: line(c,[(-20,hy+32),(-10,hy+46),(10,hy+46),(20,hy+32)],5,INK)
    c.restore()
def jam(c,x,y,s=1):
    fe(c,x,y,15*s,20*s,PUR,.15);fe(c,x-5*s,y-7*s,4*s,6*s,WH,.3,.6)
CG=(.24,.56,.33);CG2=(.13,.40,.26);BEL=(.93,.87,.55)
def croc(c,x,y,s=1,mouth=0,bl=0,mood='happy',ph=0,face=-1,wife=False,lx=0,ly=0):
    """origin = middle of the back at the water line; faces left when face=-1"""
    g,g2=((.20,.55,.50),(.08,.38,.37)) if wife else (CG,CG2)
    c.save();c.translate(x,y);c.scale(-s*face,s)
    w=sin(ph)*16
    col(c,g);c.move_to(120,-45);c.curve_to(240,-50,330,-20+w,430,-78+w);c.curve_to(380,20+w,250,62,110,50);c.close_path();c.fill()
    for i in range(5):
        px=175+i*48;py=-44+i*i*1.2-(i>3)*18+w*i/6;col(c,g2);c.move_to(px-18,py+8);c.line_to(px+4,py-24);c.line_to(px+22,py+8);c.fill()
    fe(c,0,0,205,72,g)
    for i in range(6):
        px=-110+i*48;py=-68+abs(i-2.5)**2*2.6;col(c,g2);c.move_to(px-22,py+10);c.line_to(px,py-26);c.line_to(px+22,py+10);c.fill()
    dashes(c,0,0,180,48,0,BEL,34,5,13)
    for i in range(7): fe(c,-100+i*36,-14,7,7,OC if i%2 else BEL)
    # head
    c.save();c.translate(-190,-52);c.rotate(sin(ph*.7)*.025)
    lo=mouth*.30
    c.save();c.rotate(-lo*.75);col(c,g2);rr(c,-262,8,285,36,18);c.fill();fe(c,-120,20,110,9,RED);c.restore()
    col(c,WH)
    c.save();c.rotate(lo*.55)
    for i in range(6): c.move_to(-236+i*34,10);c.line_to(-225+i*34,27);c.line_to(-214+i*34,10)
    col(c,WH);c.fill()
    col(c,g);c.move_to(40,-50);c.curve_to(-60,-66,-150,-42,-235,-44);c.curve_to(-285,-42,-285,14,-240,16);c.line_to(40,20);c.close_path();c.fill()
    fe(c,-242,-44,20,15,g);fe(c,-246,-48,6,5,INK)
    for i in range(5): fe(c,-200+i*32,-22,5,5,BEL)
    c.restore()
    fe(c,10,-18,80,58,g);fe(c,-22,16,13,8,RED,0,.4)
    fe(c,-14,-72,37,37,g);eye(c,-16,-74,25,bl,lx*face*-1 if False else lx,ly);fe(c,48,-64,26,26,g2)
    if mood=='sad': line(c,[(-46,-90),(6,-112)],8,g2)
    elif mood=='cross': line(c,[(-46,-110),(8,-92)],8,g2)
    if wife:
        for a in range(6): fe(c,44+17*cos(a*pi/3),-96+17*sin(a*pi/3),12,12,RED)
        fe(c,44,-96,10,10,OC)
        for sx in(-26,-12,0): line(c,[(-6+sx*.3,-104),(-20+sx*.8,-116)],4,INK)
    c.restore();c.restore()
def tree_face(c,x,y,s,mouth,bl,lx=0,ly=0):
    c.save();c.translate(x,y);c.scale(s,s)
    for sx in(-1,1):
        eye(c,sx*62,0,31,bl,lx,ly);leaf(c,sx*22,-44,72,sx*1.25,LEAF2)
        fe(c,sx*98,56,24,16,RED,0,.45)
    line(c,[(-14,30),(-34,66),(30,72),(18,40)],9,BRN2)
    if mouth>.1: fe(c,0,112,44+8*mouth,8+34*mouth,INK);fe(c,0,112+18*mouth,26,13*mouth,RED)
    else: line(c,[(-52,98),(-26,130),(26,130),(52,98)],11,INK)
    c.restore()
# ---- static layers
def surf(alpha=True): s=C.ImageSurface(C.FORMAT_ARGB32 if alpha else C.FORMAT_RGB24,W,H);return s,C.Context(s)
def sky(kind):
    s,c=surf(False)
    A={'day':((.55,.82,.84),(1,.93,.74)),'eve':((.93,.46,.32),(1,.84,.52)),'intro':((.99,.80,.45),(1,.93,.74))}[kind]
    g=C.LinearGradient(0,0,0,760);g.add_color_stop_rgb(0,*A[0]);g.add_color_stop_rgb(1,*A[1]);c.set_source(g);c.paint()
    sx,sy=(1560,230) if kind!='eve' else (420,420)
    fe(c,sx,sy,92,92,OC if kind!='eve' else RED);dashes(c,sx,sy,70,70,0,CR,18,6,14)
    for r,n in((122,22),(150,28)): 
        for i in range(n): fe(c,sx+r*cos(i*2*pi/n),sy+r*sin(i*2*pi/n),6,6,OC if kind!='eve' else RED)
    random.seed(5)
    for k,base,amp,f,ph in(((.50,.70,.47) if kind!='eve' else (.62,.36,.40),640,70,.0042,1),((.30,.58,.40) if kind!='eve' else (.42,.25,.38),715,45,.007,3)):
        P=lambda x:base-amp*sin(x*f+ph)-amp*.4*sin(x*f*2.3)
        col(c,k);c.move_to(0,H)
        for x in range(0,W+20,20): c.line_to(x,P(x))
        c.line_to(W,H);c.fill()
        c.set_line_width(4);c.set_line_cap(C.LINE_CAP_ROUND);col(c,CR,.35)
        for j in range(1,4):
            for x in range(j*13,W,46): c.move_to(x,P(x)+j*26);c.line_to(x+18,P(x+18)+j*26)
        c.stroke()
    return s
def canopy(c,cx,cy,rx,ry,n,seed,sz=62):
    random.seed(seed);L=[]
    fe(c,cx,cy,rx*.93,ry*.9,(.12,.40,.24))
    for i in range(n):
        a=random.uniform(0,2*pi);r=random.random()**.5;L.append((cx+rx*r*cos(a),cy+ry*r*sin(a)+20,random.uniform(-.7,.7)+cos(a)*r*.9))
    L.sort(key=lambda q:q[1])
    for i,(x,y,r) in enumerate(L): leaf(c,x,y,sz*random.uniform(.8,1.15),r,random.choice([LEAF,LEAF2,(.24,.58,.32),(.55,.70,.22)]),(.10,.36,.22))
def ground():
    s,c=surf()
    # bank
    col(c,(.80,.55,.28));c.move_to(0,770);c.curve_to(300,745,520,770,640,850);c.curve_to(700,900,690,1000,720,1080);c.line_to(0,1080);c.fill()
    col(c,LEAF2);c.move_to(0,770);c.curve_to(300,745,520,770,640,850);c.curve_to(560,815,300,800,0,815);c.fill()
    for i in range(26): fe(c,40+(i*97)%560,870+(i*53)%190,8,5,(.62,.38,.18))
    return s
def jamtree():
    s,c=surf()
    col(c,BRN2);c.move_to(170,800);c.curve_to(250,700,215,520,190,300);c.line_to(370,300);c.curve_to(360,420,400,440,560,470);c.curve_to(760,480,900,500,985,470);c.curve_to(930,540,760,545,600,540);c.curve_to(440,540,370,560,380,660);c.curve_to(385,730,420,770,470,805);c.close_path();c.fill()
    c.set_line_width(5);c.set_line_cap(C.LINE_CAP_ROUND);col(c,OC,.8)
    for j in range(4):
        for y in range(330,760,34): c.move_to(238+j*30+sin(y*.012+1)*16,y+j*9);c.rel_line_to(1,15)
    for x in range(440,920,34): c.move_to(x,512);c.rel_line_to(16,2)
    c.stroke()
    canopy(c,330,190,470,215,190,2);canopy(c,930,440,120,60,22,8,52)
    random.seed(9)
    for i in range(20): 
        x,y=random.uniform(20,720),random.uniform(170,390);y=min(y,395-abs(x-330)*.25);jam(c,x,y,1.05);jam(c,x+22,y+10,.95)
    return s
def storytree():
    s,c=surf()
    col(c,(.80,.55,.28));c.move_to(0,960);c.curve_to(600,880,1300,880,1920,960);c.line_to(1920,1080);c.line_to(0,1080);c.fill()
    col(c,LEAF2);c.move_to(0,960);c.curve_to(600,880,1300,880,1920,960);c.line_to(1920,985);c.curve_to(1300,915,600,915,0,985);c.fill()
    col(c,BRN);c.move_to(560,970);c.curve_to(740,900,745,700,700,400);c.line_to(1220,400);c.curve_to(1175,700,1180,900,1360,970);c.curve_to(1240,950,1180,960,1130,985);c.curve_to(1040,945,900,945,800,985);c.curve_to(730,955,660,955,560,970);c.fill()
    c.set_line_width(6);c.set_line_cap(C.LINE_CAP_ROUND);col(c,OC,.75)
    for j in range(15):
        if 3<j<11: ys=range(890,945,30)
        else: ys=range(470,930,34)
        for y in ys: c.move_to(752+j*30+(j-7)*max(0,y-800)*.06,y+(j%2)*14);c.rel_line_to(0,16)
    c.stroke();return s
def storycan():
    s,c=surf();canopy(c,960,250,820,270,330,4,78);return s
def river(c,t,y0=790,al=1,x0=0,eve=False,front=False):
    B=[(.16,.50,.62),(.11,.42,.57),(.08,.34,.51)] if not eve else [(.40,.26,.45),(.32,.20,.42),(.25,.15,.37)]
    for i,k in enumerate(B):
        yy=y0+i*88+(0 if not front else 0)
        col(c,k,al if i==0 else al);c.move_to(x0,H)
        for x in range(x0,W+30,30): c.line_to(x,yy+9*sin(x*.013+t*(1.5+i*.4)+i*2))
        c.line_to(W,H);c.fill()
        c.set_line_width(5);c.set_line_cap(C.LINE_CAP_ROUND);col(c,CR,.45*al)
        for x in range(x0-100,W,150):
            q=x+((t*26*(1+i*.3)+i*70)%150);y=yy+40+7*sin(q*.013+t*1.5);c.move_to(q,y);c.curve_to(q+16,y-13,q+32,y-13,q+48,y);c.curve_to(q+60,y+9,q+72,y+9,q+84,y)
        c.stroke()
