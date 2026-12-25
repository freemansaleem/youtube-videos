import sys;sys.path.insert(0,'..')
from art2 import *
import sys,os,subprocess
M={m['name']:m for m in json.load(open('meta.json'))};ENV=json.load(open('env.json'))
IS=sky('intro');ST=storytree();SC=storycan();JG=jungle();FT=frame_trees()
def put(c,s,x=0,y=0): c.set_source_surface(s,x,y);c.paint()
def heart(c,x,y,s,k,a=1):
    c.save();c.translate(x,y);c.scale(s,s);col(c,k,a);c.move_to(0,.9);c.curve_to(-1.5,-.1,-1,-1.1,-.45,-.95);c.curve_to(-.1,-.9,0,-.6,0,-.45);c.curve_to(0,-.6,.1,-.9,.45,-.95);c.curve_to(1,-1.1,1.5,-.1,0,.9);c.fill();c.restore()
def splash(c,x,y,t,s=1):
    if 0<t<1:
        for i in range(14):
            a=-pi*(i+1)/15;v=300*s;fe(c,x+v*cos(a)*t*1.1,y+v*1.9*sin(a)*t+520*s*t*t,13*(1-t*.8),17*(1-t*.8),(.62,.85,.95))
def treeS(c,t,mo,bl,look=(0,0),sw=1):
    put(c,IS);put(c,ST);tree_face(c,960,600,1.18,mo,bl,*look)
    c.save();c.translate(960,480);c.rotate(sin(t*(.9 if sw==1 else 2.4))*.012*sw);c.translate(-960,-480);put(c,SC);c.restore()
def stage(c): put(c,JG);put(c,FT)
def waves(c,x,y,t,k=RED,n=4):
    for i in range(n):
        q=(t*1.4+i/n)%1;c.set_line_width(13*(1-q));col(c,k,.75*(1-q));c.set_line_cap(C.LINE_CAP_ROUND)
        for d in(0,pi): c.new_sub_path();c.arc(x,y,170+330*q,d-.5,d+.5);c.stroke()
def shake(c,t,a): c.translate(960+sin(t*61)*a,540+cos(t*53)*a);c.scale(1+a*.0025,1+a*.0035);c.translate(-960,-540)
def roarmouth(k,D): return cl(min(k/.18,(D-k)/.35)) if 0<k<D else 0
def intro(c,t,L,sp,bl):
    treeS(c,t,sp('T'),bl,(.7,-.7) if L[1][0]<t<L[2][0] else (0,0),2.2 if L[1][0]<t<L[2][0]+1 else 1)
    k=t-(L[1][1]-1.5)
    if k>0:
        p=ss((k-1.2)/1.3);x=1330-370*p+90*sin(k*3.2)*(1-p)*(k>1.2);y=350+250*p;z=95+520*ss((k-2.5)/.7);q=ss((k-2.5)/.7)
        if q>0: col(c,INK,.30*q);c.paint()
        c.save();c.translate(x,y+q*430);c.scale(1+.45*q,1);leaf(c,0,0,z*(1+.5*q),(1-p)*sin(k*(9 if k<1.2 else 3))*.7,(.93,.55,.16),(.84,.42,.12));c.restore()
        if q>.8:
            b=back((k-3.1)/.45);c.save();c.translate(960,560);c.scale(max(b,.01),max(b,.01));text(c,'शेर और',0,-20,165,CR);text(c,'ख़रगोश',0,140,175,CR);c.restore()
def king(c,t,L,sp,bl):
    c.save();rk=t-L[1][1]-.05;ro=roarmouth(rk,1.4);shake(c,t,7*ro);stage(c)
    x=960;e=ss((t-.2)/1.2)
    if ro>.1: waves(c,x,560,rk)
    a=.4+(1.9 if L[1][0]<t<L[1][1]+1.4 else 0)
    lion(c,x,905+(1-e)*500,1.35,max(sp('L'),ro),bl,'cross' if L[1][0]-.2<t<L[2][0] else 'happy',a,a,0,0,0,t)
    c.restore()
    if t>L[2][0]:
        q=ss((t-L[2][0]-2.2)/.5)
        for i in range(5):
            s=q*(1+.2*sin(t*5+i));X=640+i*160;Y=330-90*sin((i+.5)/5*pi);c.save();c.translate(X,Y);c.rotate(t*.5+i);col(c,CR)
            for j in range(8): 
                r=(26 if j%2==0 else 9)*s;(c.move_to if j==0 else c.line_to)(r*cos(j*pi/4),r*sin(j*pi/4))
            c.fill();c.restore()
def pile(c,x,y,n):
    for i in range(n):
        X=x+(i%4)*52-78+(i//4)*26;Y=y-(i//4)*34
        if i%2: line(c,[(X-20,Y-10),(X-4,Y+8),(X+22,Y-4)],17,(1,.80,.25))
        else: fe(c,X,Y,22,20,[RED,PUR,LEAF2][i%3])
def food(c,t,L,sp,bl):
    stage(c);eat=t>L[3][0]
    n=8 if t>L[1][1] else 3
    if t>L[2][1]: n=11
    if eat: n=max(0,int(11-(t-L[3][0])*4.5))
    lion(c,1370,905,1.22,.55*abs(sin(t*8)) if eat and t<L[3][0]+2.6 else sp('L'),bl,'cross' if t<L[1][0]-.1 else 'happy',.4,1.1 if t<L[0][1] else .4 if not eat else .9+.5*sin(t*8),-.6,0,0,t)
    pile(c,1080,965,n)
    if t>L[1][0]-.2:
        q=ss((t-L[1][0]+.2)/2);elephant(c,-300+800*q,960+abs(sin(t*5))*-8*(q<1),1.0,bl,t,'sad' if t>L[1][0]+1.5 else 'happy',t<L[1][1],1,0)
    if t>L[2][0]-.1:
        q=ss((t-L[2][0]+.1)/1.9);bird(c,200+640*q,330+120*q+14*sin(t*4),1.35,t,t<L[2][1])
    if t>L[3][0]+2.6:
        for i,(x,y) in enumerate(((560,560),(860,330))):
            q=back((t-L[3][0]-2.8-i*.3)/.4)
            if q>0.01: fe(c,x,y,84*q,60*q,CR);col(c,BRN);c.new_sub_path();c.arc(x,y-8*q,42*q,0,pi);c.close_path();c.fill();fe(c,x,y-8*q,42*q,11*q,BRN2);line(c,[(x-14*q,y+34*q),(x+14*q,y+34*q)],8*q,BRN)
def roar(c,t,L,sp,bl):
    k=t-L[1][1]-.1;ro=roarmouth(k,2.3)
    c.save();shake(c,t,9*ro);stage(c)
    if ro>.1: waves(c,960,520,k,RED,5)
    d=sum(t>L[1][0]+x for x in(.05,.75,1.45)) if t<L[1][1]+.1 else 0
    lion(c,960,960+(t<L[0][1])*0,1.55*(1+.05*ro),ro,bl if ro<.1 else 0,'cross' if ro>.1 else 'happy',.4+1.9*ro,.4+1.9*ro,0,0,0,t)
    elephant(c,300,985,.72,bl,t,'happy',False,1,ro);bird(c,1600,620+14*sin(t*4),1.4,t,False,-1);hare(c,1560,985,1.1,ro,bl,'happy',.5+1.8*ro,.5+1.8*ro,-.5,0,0,t)
    c.restore()
    if d:
        q=back((t-L[1][0]-(.05,.75,1.45)[d-1])/.3);c.save();c.translate(960,250);c.scale(max(q,.01),max(q,.01));fe(c,0,0,130,130,CR);dashes(c,0,0,112,112,0,RED,24,7,16);text(c,str(d),0,62,185,RED,'Poppins');c.restore()
WX,WY=1330,700
def hare_s(c,t,L,sp,bl):
    stage(c);w=t>L[2][0]-.3
    if not w:
        x=-150+1050*ss((t-.3)/2.4);hop=abs(sin(t*7))*60*(t<2.7)
        hare(c,x,940-hop,1.9,sp('H'),bl,'happy',.5,2.2+.2*sin(t*8) if L[1][0]<t<L[1][1] else .5,0,0,0,t)
        if L[1][0]+1.6<t:
            q=back((t-L[1][0]-1.6)/.4)
            for i in range(9): 
                a=-pi*(i+1)/10;line(c,[(x+150*cos(a),600+150*sin(a)),(x+(150+50*q)*cos(a),600+(150+50*q)*sin(a))],10,OC)
    else:
        k=t-L[2][0];x=300+650*ss(k/1.8);see=k>2.6
        well_back(c,WX,WY);well_front(c,WX,WY)
        hare(c,x+50*ss((k-1.9)/.6),905-abs(sin(t*7))*55*(k<1.8),1.75,sp('H'),bl,'happy',.5,1.5 if see and t<L[3][0] else 2.5 if t>L[3][0] else .5,.8,.4 if see else 0,.12*ss((k-2)/.6)*(t<L[3][0]),t)
        q=ss((k-2.7)/.4)*(1-ss((t-L[3][0]+.2)/.3))
        if q>.01:
            c.save();c.translate(WX,330);c.scale(q,q);fe(c,0,0,250,205,CR);ell(c,0,0,228,184);c.clip();col(c,(.16,.50,.62));c.paint()
            for i in range(3): c.set_line_width(5);col(c,CR,.4);ell(c,0,20,90+i*60+8*sin(t*3),50+i*40);c.stroke()
            c.rotate(.03*sin(t*4));hare(c,0,190,1.25,0,bl,'happy',.5,.5,0,0,0,t);col(c,(.16,.50,.62),.35);c.paint();c.restore()
        if t>L[3][0]:
            q=back((t-L[3][0])/.4);c.save();c.translate(1235,330);c.scale(max(q,.01),max(q,.01));fe(c,0,0,62,70,(1,.85,.30));col(c,INK);rr(c,-26,58,52,34,8);c.fill()
            for i in range(9): a=pi+pi*(i)/8;line(c,[(95*cos(a),95*sin(a)),(130*cos(a),130*sin(a))],9,OC)
            c.restore()
def late(c,t,L,sp,bl):
    stage(c);an=t<L[2][0]
    if an: waves(c,1330,560,t*.4,RED,2)
    lion(c,1330,925,1.35,sp('L'),bl,'cross',.4+(1.2 if L[1][0]<t<L[1][1] else 0),1.9 if t>L[3][0] else .4,-.7,.3,.02*sin(t*30)*an,t)
    x=-150+720*ss((t-.6)/3);hop=abs(sin(t*4))*35*(t<3.6)
    hare(c,x,945-hop,1.45,sp('H'),bl,'happy',.5+(1.2 if t>L[2][0] else 0),.5+(1.6+.3*sin(t*5) if L[2][0]<t<L[2][1] else 0),.7,-.5,0,t)
    q=ss((t-L[2][0]-1.8)/.4)*(1-ss((t-L[3][0])/.3))
    if q>.01:
        fe(c,690,610,14*q,14*q,CR);fe(c,735,545,22*q,22*q,CR);c.save();c.translate(850,340);c.scale(q,q);fe(c,0,0,240,190,CR);lion(c,0,35,.95,0,0,'happy',0,0,0,0,0,t,False,True);c.restore()
def well(c,t,L,sp,bl):
    look=L[2][0]+1<t<L[5][0]-.1
    if look:
        rk=t-L[4][1]-.0;r1=roarmouth(t-L[4][0]-.1,1.0);r2=roarmouth(rk,2.1);ro=max(r1,r2)
        col(c,(.42,.38,.46));c.paint()
        c.save();shake(c,t,8*ro)
        for r in range(4):
            for i in range(26):
                a=(i+.5*(r%2))*2*pi/26;R=1080-r*150
                c.save();c.translate(960,540);c.rotate(a);col(c,((.62,.57,.62),(.54,.49,.56),(.46,.41,.49),(.36,.32,.41))[r]);rr(c,R-140,-R*.112,138,R*.224,18);c.fill();c.restore()
        fe(c,960,540,480,480,INK);fe(c,960,540,455,455,(.11,.42,.57))
        ell(c,960,540,455,455);c.save();c.clip()
        for i in range(5):
            q=(t*.22+i/5)%1;c.set_line_width(7);col(c,(.62,.85,.95),.55*(1-q));ell(c,960,540,80+400*q,80+400*q);c.stroke()
        c.translate(960,575);c.rotate(.04*sin(t*2.3));c.scale(1+.03*sin(t*4),1-.03*sin(t*4))
        lion(c,0,0,2.1,max(sp('L'),ro),bl,'cross' if t>L[3][0]-.2 else 'happy',0,0,0,0,0,t,False,True)
        col(c,(.11,.42,.57),.34);c.paint();c.restore()
        if ro>.1: waves(c,960,540,t,CR,4)
        c.restore()
        q=ss((t-L[2][1]+.8)/.4)*(1-ss((t-L[3][0]+.2)/.2))
        if q>.01: c.save();c.translate(1620,260);c.scale(q,q);fe(c,0,0,150,150,CR);text(c,'?',0,82+5*sin(t*4),240,RED);c.restore()
        return
    j=t-(L[5][0]+1.35)
    stage(c)
    x=-250+1010*ss((t-.2)/3) if t<L[4][0] else 760
    hx=x+230 if t<L[1][0]-.4 else 1000
    if t<L[4][0]:
        hx=min(-20+1000*ss((t-.2)/2.6),1000)
        well_back(c,WX,WY);well_front(c,WX,WY)
        lion(c,x-120,925-abs(sin(t*5))*16*(t<3.2),1.3,sp('L'),bl,'cross',.4,.4,.7,0,0,t)
        hare(c,hx,945-abs(sin(t*7))*45*(t<2.8),1.45,sp('H'),bl,'happy',.5,1.6 if L[1][0]<t else .5,-.6 if L[1][0]<t<L[1][1] else .6,-.3,0,t)
    else:
        hare(c,470,945,1.45,0,bl,'happy',.5+(1.8 if j>.6 else 0),.5+(1.8 if j>.6 else 0),.7,-.2,0,t)
        well_back(c,WX,WY);q=cl(j/.8)
        X=850+(WX-850)*q;Y=925+(WY+240-925)*q-900*q*(1-q)
        if q<1 or j<=0:
            c.save()
            if q>.5: c.rectangle(-500,-900,3000,900+WY+10);c.clip()
            lion(c,X,Y,1.3-.25*q,.9 if j>0 else 0,0,'cross',.4+2*(j>0),.4+2*(j>0),.5,.3,.25*q,t);c.restore()
        well_front(c,WX,WY);splash(c,WX,WY,j-.8,1.6)
        if j>.85:
            b=back((j-.85)/.35);c.save();c.translate(WX,300);c.rotate(-.08);c.scale(max(b,.01),max(b,.01));text(c,'छपाक!',0,60,230,(.08,.34,.51));c.restore()
def rescue(c,t,L,sp,bl):
    stage(c);pull=t>L[3][0];out=t>L[4][0]+.4;end=t>L[5][0]-.2
    if not end:
        r=ss((t-L[3][0])/3.2) if pull else 0;tug=12*sin(t*7) if pull and not out else 0
        well_back(c,WX,WY)
        c.save();c.rectangle(0,-200,W,200+WY+30);c.clip()
        y=WY+115+8*sin(t*2) if not out else WY+115-200*back((t-L[4][0]-.4)/.7)
        if pull and not out: y-=35*r
        lion(c,WX,y+130,1.12,sp('L'),bl,'sad' if t<L[3][0] else 'happy',2.3,2.3,-.6,-.2,0,t,True);c.restore()
        well_front(c,WX,WY)
        if pull: line(c,[(330+tug,850),(640+tug,800),(900+tug*.6,760),(WX-60,WY-40)],14,(.80,.62,.35))
        elephant(c,230+tug-(1-ss((t-L[2][0]+.4)/1.2))*600,965,.85,bl,t,'happy',False,1,.0)
        hare(c,820+tug if pull else 960,945,1.4,sp('H'),bl,'happy',1.3 if pull else .5,1.4 if pull else (1.2+.3*sin(t*5) if L[1][0]<t<L[1][1] else .5),.7,-.3,-.12 if pull and not out else 0,t)
        if t>L[2][0]: bird(c,620+tug,560+12*sin(t*4),1.2,t,False,1)
    else:
        lion(c,1160,915,1.25,sp('L'),bl,'happy',.5,1.0+.2*sin(t*4),-.3,0,0,t,True,False,True);elephant(c,330,965,.95,bl,t,'happy',False,1,.5+.5*sin(t*3));hare(c,790,965,1.45,.3*abs(sin(t*6)),bl,'happy',2.3+.2*sin(t*8),.6,.4,-.3,0,t);bird(c,1560,520+14*sin(t*4),1.35,t,False,-1)
        pile(c,960,1010,11);[heart(c,560+i*230,330+20*sin(t*3+i),30,RED,ss((t-L[5][0]-1)/.4)) for i in range(4)]
def outro(c,t,L,sp,bl):
    treeS(c,t,sp('T'),bl)
    def disc(xx,t0,t1,k,fn):
        q=back((t-t0)/.5)*(1-ss((t-t1)/.3))
        if t>t0 and q>.01:
            c.save();c.translate(xx,620);c.scale(q,q);fe(c,0,0,250,250,CR);dashes(c,0,0,228,228,0,k,44,7,18);ell(c,0,0,214,214);c.save();c.clip();fn();c.restore();c.restore()
    def f1(): lion(c,-60,215,.80,0,bl,'sad',.4,.4,.5,.4,0,t);hare(c,110,180,.95,.0,bl,'happy',.5,2.4,-.4,0,0,t)
    def f2(): lion(c,0,40,1.15,.3+.3*abs(sin(t*3)),bl,'cross',0,0,0,0,0,t,False,True)
    def f3():
        c.save();c.scale(.72,.72);well_back(c,0,-70);well_front(c,0,-70);c.restore()
        c.set_line_width(26);col(c,RED);c.new_sub_path();c.arc(0,0,185,0,2*pi);c.stroke();line(c,[(-130,-130),(130,130)],26,RED)
    disc(330,L[1][0],L[3][0]-.3,TE,f1);disc(1590,L[2][0],L[3][0]-.3,RED,f2);disc(330,L[3][0]+.1,L[4][0]-.2,RED,f3)
    if t>L[4][0]:
        q=back((t-L[4][0])/.6)
        for i,x in enumerate((330,1590)):
            c.save();c.translate(x,760);c.rotate(.06*sin(t*2+i));leaf(c,0,0,330*q,0,(.55,.72,.24),(.20,.48,.24));text(c,'?',0,-120,170*max(q,0)+1,CR);c.restore()
        w=ss((t-L[4][0]-3)/.5)
        if w>0: c.save();c.translate(960,915+(1-w)*200);col(c,RED);rr(c,-330,-80,660,150,40);c.fill();text(c,'कहानी पेड़',0,40,150,CR);c.restore()
F=dict(intro=intro,king=king,food=food,roar=roar,hare=hare_s,late=late,well=well,rescue=rescue,outro=outro)
def frame(n,i):
    m=M[n];t=i/30;D=m['frames']/30;L=m['lines'];g=i+round(m['start']*30)
    act=next((l[2] for l in L if l[0]-.02<=t<=l[1]),None)
    e=sum(ENV[min(max(g+d,0),len(ENV)-1)] for d in(-1,0,1))/3
    sp=lambda who:cl(e/.13)**.8 if act==who else 0
    q=(g/30)%3.7;bl=1-abs(q-.08)/.08 if q<.16 else 0
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);F[n](c,t,L,sp,cl(bl));c.identity_matrix()
    a=max(1-t/.35 if n!='intro' or t<.35 else 0,(t-D+.3)/.3 if n!='outro' else (t-D+.8)/.7)
    if a>0: col(c,CR,cl(a));c.paint()
    return s
if __name__=='__main__':
    if sys.argv[1]=='still':
        for a in sys.argv[2:]:
            n,f=a.split(':');frame(n,int(float(f)*30)).write_to_png(f's_{n}_{float(f):05.1f}.png')
    else:
        for a in sys.argv[2:]:
            n=a;p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r 30 -i - -vf format=yuv420p -c:v libx264 -crf 20 -preset veryfast -threads 1 -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 _{n}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
            for i in range(M[n]['frames']): p.stdin.write(bytes(frame(n,i).get_data()))
            p.stdin.close()
            if p.wait()==0: os.rename(f'_{n}.tmp.mp4',f'{n}.mp4');print(n,'ok',flush=True)
