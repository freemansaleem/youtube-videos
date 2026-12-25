from art import *
LY=(.93,.62,.18);LY2=(.78,.44,.13);MN=(.74,.25,.12);MN2=(.90,.42,.14);GRY=(.90,.88,.93);GRY2=(.66,.62,.76);PNK=(.95,.60,.62);ELE=(.45,.50,.66);ELE2=(.32,.36,.52)
def lion(c,x,y,s=1,mouth=0,bl=0,mood='happy',aL=.4,aR=.4,lx=0,ly=0,rot=0,t=0,wet=False,head=False,crown_=True,k=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if not head:
        sw=sin(t*2)*24;line(c,[(50,-10),(170,20),(190,-90+sw),(150+sw,-140)],18,LY2);fe(c,150+sw,-150,24,30,MN,.3)
        fe(c,0,-95,98,112,LY);dashes(c,0,-95,84,98,0,CR,26,4,12);fe(c,0,-85,58,76,TAN)
        for sx in(-1,1): fe(c,sx*80,-22,44,40,LY2);fe(c,sx*92,8,42,20,TAN);[line(c,[(sx*92-14+i*14,2),(sx*92-14+i*14,12)],4,LY2) for i in range(3)]
        for sx,a in((-1,aL),(1,aR)):
            x0,y0=sx*72,-160;ex,ey=x0+sx*sin(a)*66,y0+cos(a)*66;hx,hy=ex+sx*sin(a+.4)*56,ey+cos(a+.4)*56
            line(c,[(x0,y0),(ex,ey),(hx,hy)],38,LY);fe(c,hx,hy,27,25,TAN)
    c.save();c.translate(0,-285 if not head else 0)
    dr=.0 if not wet else .55
    for ring,(R,n,k1,z) in enumerate(((104,18,MN,92),(88,16,MN2,76))):
        for i in range(n):
            a=i*2*pi/n+ring*.2+.02*sin(t*3+i);px,py=R*sin(a)*.72,-R*cos(a)*.72
            ra=a+(pi-a if a<pi else pi-a)*dr;leaf(c,px,py,z,ra,k1)
    for sx in(-1,1): fe(c,sx*74,-70,26,26,LY);fe(c,sx*74,-70,14,14,TAN)
    fe(c,0,0,96,90,LY)
    for i in(-1,0,1): line(c,[(i*18,-72),(i*14,-54)],7,LY2)
    fe(c,0,38,56,40,TAN)
    for sx in(-1,1):
        eye(c,sx*38,-10,20,bl,lx,ly)
        if mood=='cross': line(c,[(sx*16,-30),(sx*60,-50)],10,MN)
        elif mood=='sad': line(c,[(sx*18,-50),(sx*58,-34)],9,MN)
        else: line(c,[(sx*22,-44),(sx*38,-52),(sx*56,-42)],8,MN)
        fe(c,sx*66,24,14,10,RED,0,.35)
        for j in range(3): fe(c,sx*(26+j*9),40+(j%2)*8,3,3,LY2)
    col(c,INK);c.move_to(-17,12);c.line_to(17,12);c.line_to(0,30);c.close_path();c.fill()
    if mouth>.1:
        fe(c,0,58,24+16*mouth,6+30*mouth,INK);fe(c,0,58+16*mouth,16+8*mouth,12*mouth,RED)
        if mouth>.4: 
            for sx in(-1,1): col(c,WH);c.move_to(sx*22-7,40);c.line_to(sx*22,54);c.line_to(sx*22+7,40);c.fill()
    elif mood in('sad','cross'): line(c,[(-24,64),(-10,52),(10,52),(24,64)],7,INK)
    else: line(c,[(-30,48),(-14,66),(0,48)],7,INK) if False else line(c,[(-28,48),(-12,68),(12,68),(28,48)],7,INK)
    if crown_:
        col(c,OC);c.move_to(-46,-84);c.line_to(-56,-140);c.line_to(-24,-112);c.line_to(0,-152);c.line_to(24,-112);c.line_to(56,-140);c.line_to(46,-84);c.close_path();c.fill()
        for q in((-28,-98),(0,-104),(28,-98)): fe(c,*q,7,7,RED)
    if wet:
        for i in range(8):
            q=(t*.8+i*.37)%1;fe(c,-110+i*31,-30+170*q,5,9,(.62,.85,.95),0,1-q)
    c.restore();c.restore()
def hare(c,x,y,s=1,mouth=0,bl=0,mood='happy',aL=.5,aR=.5,lx=0,ly=0,rot=0,t=0,item=None):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    fe(c,48,-26,20,20,WH)
    for sx in(-1,1): fe(c,sx*36,-2,34,14,GRY2)
    fe(c,0,-58,48,60,GRY);dashes(c,0,-58,39,51,0,TE,16,4,9);fe(c,0,-50,28,38,WH)
    for sx,a in((-1,aL),(1,aR)):
        x0,y0=sx*36,-88;ex,ey=x0+sx*sin(a)*36,y0+cos(a)*36;hx,hy=ex+sx*sin(a+.4)*32,ey+cos(a+.4)*32
        line(c,[(x0,y0),(ex,ey),(hx,hy)],18,GRY);fe(c,hx,hy,13,13,WH)
    for sx in(-1,1):
        w=.13+.07*sin(t*3+sx);c.save();c.translate(sx*24,-190);c.rotate(sx*w);fe(c,0,-58,19,66,GRY);fe(c,0,-54,10,50,PNK);c.restore()
    fe(c,0,-152,58,52,GRY);fe(c,0,-134,32,24,WH)
    for sx in(-1,1):
        eye(c,sx*23,-162,14,bl,lx,ly);fe(c,sx*40,-138,10,7,RED,0,.35)
        line(c,[(sx*14,-190),(sx*30,-192 if mood=='happy' else -184)],5,GRY2)
        for j in(0,1): line(c,[(sx*30,-136+j*8),(sx*60,-140+j*14)],3,GRY2)
    fe(c,0,-146,7,5,RED)
    if mouth>.12: fe(c,0,-126,10+4*mouth,4+11*mouth,INK);fe(c,0,-120,6,5*mouth,RED)
    else: line(c,[(-11,-134),(-5,-126),(5,-126),(11,-134)],4,INK)
    col(c,WH);rr(c,-6,-133,12,10,2);c.fill()
    c.restore()
def elephant(c,x,y,s=1,bl=0,t=0,mood='happy',item=False,f=1,up=0):
    """faces right"""
    c.save();c.translate(x,y);c.scale(s*f,s)
    line(c,[(-150,-170),(-185,-130),(-180,-90)],9,ELE2)
    for px,k in((-95,ELE2),(60,ELE2),(-55,ELE),(100,ELE)): col(c,k);rr(c,px-32,-110,64,112,18);c.fill();[fe(c,px-18+i*18,-6,7,6,CR) for i in range(3)]
    fe(c,0,-170,165,112,ELE);dashes(c,0,-170,142,90,0,OC,34,5,14)
    fe(c,150,-235,88,84,ELE)
    a=up
    line(c,[(215,-225),(290,-190+a*-40),(290,-90-a*120),(240+a*60,-70-a*170)],42,ELE)
    if item:
        for i in range(4): line(c,[(236-i*3+a*60,-66-a*170),(214+i*14+a*60,-40-a*170),(212+i*18+a*60,-14-a*170)],15,OC if i%2 else (1,.80,.25))
    col(c,CR);c.move_to(196,-190);c.curve_to(215,-150,240,-150,262,-168);c.curve_to(240,-172,225,-185,222,-200);c.fill()
    c.save();c.translate(95,-245);c.rotate(.12*sin(t*2.2));fe(c,-20,12,66,84,ELE2);fe(c,-18,14,46,62,PNK,0,.55);dashes(c,-20,12,56,74,0,CR,22,4,10);c.restore()
    eye(c,180,-255,16,bl,.4,.2)
    if mood=='sad': line(c,[(158,-280),(196,-292)],7,ELE2)
    c.restore()
def bird(c,x,y,s=1,t=0,item=False,f=1,fly=True):
    c.save();c.translate(x,y);c.scale(s*f,s);w=sin(t*16)*.7 if fly else .5
    col(c,TE);c.move_to(-34,0);c.line_to(-92,-18);c.line_to(-84,8);c.line_to(-94,26);c.close_path();c.fill()
    fe(c,0,0,46,36,RED);fe(c,38,-26,26,25,RED);fe(c,8,12,30,20,CR)
    c.save();c.translate(-6,-8);c.rotate(-.5+w);fe(c,-24,-14,38,18,TE);dashes(c,-24,-14,28,11,0,OC,10,3,7);c.restore()
    col(c,OC);c.move_to(60,-34);c.line_to(88,-24);c.line_to(60,-16);c.fill();eye(c,44,-30,8,0,.3,0)
    if item: line(c,[(84,-24),(92,2)],3,BRN2);fe(c,94,24,24,24,BRN);fe(c,94,6,12,5,OC);[fe(c,84+i*10,22+(i%2)*8,3,4,OC) for i in range(3)]
    c.restore()
def jungle():
    s,c=surf(False);g=C.LinearGradient(0,0,0,800);g.add_color_stop_rgb(0,.98,.74,.45);g.add_color_stop_rgb(1,1,.94,.76);c.set_source(g);c.paint()
    fe(c,960,250,100,100,RED);dashes(c,960,250,78,78,0,CR,18,6,14)
    for r,n in((132,24),(162,30)):
        for i in range(n): fe(c,960+r*cos(i*2*pi/n),250+r*sin(i*2*pi/n),6,6,RED)
    random.seed(12)
    for k,base,h in(((.62,.76,.50),600,260),((.34,.60,.42),700,300)):
        for i in range(11):
            x=i*200-40+random.uniform(-40,40);hh=h*random.uniform(.6,1.1)*(1 if abs(x-960)>330 else .35);col(c,tuple(v*.8 for v in k));c.rectangle(x-10,base-hh*.4,20,hh);c.fill()
            fe(c,x,base-hh*.6,105,hh*.55,k);dashes(c,x,base-hh*.6,78,hh*.40,0,CR,18,4,12)
        col(c,k);c.rectangle(0,base,W,H);c.fill()
    col(c,LEAF2);c.move_to(0,800);c.curve_to(500,760,1400,760,W,800);c.line_to(W,H);c.line_to(0,H);c.fill()
    c.set_line_width(5);c.set_line_cap(C.LINE_CAP_ROUND);col(c,LEAF)
    for i in range(120):
        x,y=random.uniform(0,W),random.uniform(820,1060);c.move_to(x,y);c.rel_line_to(-6,-16);c.move_to(x+5,y);c.rel_line_to(3,-20)
    c.stroke()
    for i in range(16):
        x,y=random.uniform(0,W),random.uniform(850,1050)
        for a in range(5): fe(c,x+9*cos(a*1.257),y+9*sin(a*1.257),7,7,random.choice([CR,RED,OC]) if False else CR)
        fe(c,x,y,5,5,OC)
    return s
def frame_trees():
    s,c=surf()
    for x,f in((60,1),(1860,-1)):
        col(c,BRN2);c.move_to(x-90,900);c.curve_to(x-30,820,x-45,500,x-60,0);c.line_to(x+60,0);c.curve_to(x+45,500,x+30,820,x+90,900);c.close_path();c.fill()
        c.set_line_width(5);c.set_line_cap(C.LINE_CAP_ROUND);col(c,OC,.75)
        for j in range(3):
            for y in range(220,840,36): c.move_to(x-26+j*26,y+j*10);c.rel_line_to(0,16)
        c.stroke();canopy(c,x+f*40,90,330,170,95,int(x),74)
    return s
def well_back(c,x,y):
    fe(c,x,y,215,62,(.45,.42,.50));fe(c,x,y+4,172,44,INK)
def well_front(c,x,y):
    col(c,(.62,.57,.62));c.move_to(x-215,y);c.curve_to(x-200,y+82,x+200,y+82,x+215,y);c.line_to(x+205,y+205);c.curve_to(x+150,y+262,x-150,y+262,x-205,y+205);c.close_path();c.fill()
    c.save();c.move_to(x-215,y);c.curve_to(x-200,y+82,x+200,y+82,x+215,y);c.line_to(x+205,y+205);c.curve_to(x+150,y+262,x-150,y+262,x-205,y+205);c.close_path();c.clip()
    c.set_line_width(7);col(c,(.42,.38,.46))
    for r in range(4):
        yy=y+48+r*52;c.move_to(x-230,yy-46);c.curve_to(x-120,yy+18,x+120,yy+18,x+230,yy-46);c.stroke()
        for i in range(-3,4):
            X=x+i*66+(33 if r%2 else 0);d=14-abs(X-x)*.17;c.move_to(X,yy+d-14);c.line_to(X,yy+d+38);c.stroke()
    c.restore()
