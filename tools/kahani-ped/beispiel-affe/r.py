import sys;sys.path.insert(0,'..')
from art import *
import sys,os,subprocess
M={m['name']:m for m in json.load(open('meta.json'))};ENV=json.load(open('env.json'))
SKY={k:sky(k) for k in('day','eve','intro')};JT=jamtree();GD=ground();ST=storytree();SC=storycan()
def put(c,s,x=0,y=0): c.set_source_surface(s,x,y);c.paint()
def splash(c,x,y,t,s=1):
    if 0<t<.8:
        for i in range(9):
            a=-pi*(i+1)/10;v=210*s;fe(c,x+v*cos(a)*t*1.3,y+v*1.5*sin(a)*t+420*s*t*t,10*(1-t),13*(1-t),(.80,.94,.95))
def treeS(c,t,mo,bl,look=(0,0),sw=1):
    put(c,SKY['intro']);put(c,ST);tree_face(c,960,600,1.18,mo,bl,*look)
    c.save();c.translate(960,480);c.rotate(sin(t*.9)*.012*sw);c.translate(-960,-480);put(c,SC);c.restore()
def world(c,t,eve=False): put(c,SKY['eve' if eve else 'day']);river(c,t,eve=eve)
def bank(c,t): put(c,GD);put(c,JT)
def water_front(c,t,x0=0,y=812,eve=False,g=True):
    c.save();c.rectangle(x0,y-20,W,H);c.clip();river(c,t+.4,y,.93,x0,eve);c.restore()
    if g: put(c,GD)
SEAT=(800,478)
def intro(c,t,L,sp,bl):
    treeS(c,t,sp('T'),bl,(0,-.6 if L[2][0]<t<L[3][0]+1 else 0))
    k=t-(L[2][1]+.1)
    if k>0:
        p=ss(k/1.5);x=1330-370*p+90*sin(k*3.2)*(1-p);y=360+240*p;z=95+520*ss((k-1.3)/.7)
        q=ss((k-1.3)/.7)
        if q>0: col(c,INK,.30*q);c.paint()
        c.save();c.translate(x,y+q*430);c.scale(1+.45*q,1);leaf(c,0,0,z*(1+.5*q),(1-p)*sin(k*3)*1.1,(.42,.64,.22),(.36,.57,.20));c.restore()
        if q>.8:
            a=cl((q-.8)*5);b=back((k-1.9)/.45)
            c.save();c.translate(960,560);c.scale(max(b,.01),max(b,.01));text(c,'बंदर और',0,-20,165,CR,a=a);text(c,'मगरमच्छ',0,140,165,CR,a=a);c.restore()
def swing(t): return sin(t*2.2)*.10
def river_s(c,t,L,sp,bl):
    world(c,t);bank(c,t);sad=t>L[2][0]
    eat=L[1][0]<t<L[1][1]
    a=1.0+ (1.2+.35*sin(t*9) if eat else .1*sin(t*2))
    monkey(c,*SEAT,1.12,.35*abs(sin(t*9)) if eat else 0,bl,.4,a,'think' if sad else 'happy',.8 if sad else 0,.5 if sad else 0,swing(t) if eat else sin(t*1.5)*.02,t*2.5,item=eat)
def cx_in(t,t0): return 1250+(1-ss((t-t0)/3.2))*1100
def meet(c,t,L,sp,bl):
    world(c,t);bank(c,t);x=cx_in(t,L[0][0]-.3);thr=L[2][1]-.5
    e=L[3][0]
    give=t>L[2][0]
    monkey(c,*SEAT,1.12,sp('M'),bl,.5+(1.9+.3*sin(t*8) if L[2][0]<t<L[2][0]+1.6 or t>L[4][0] else 0),.9+(.7 if give and t<thr else 0),'happy',.7,.6,sin(t*1.5)*.02,t*2.5,item=give and t<thr)
    k=t-thr;mo=sp('C')
    if 0<k<1.1: mo=max(mo,1-abs(k-.6)*.6)
    if 0<k<.85: 
        for j in range(3): 
            q=cl((k-j*.09)/.65);jam(c,930+(x-420-930)*q,370+(760-370)*q-240*q*(1-q)*1.2,1.4) if q<1 else 0
    croc(c,x,820+6*sin(t*2),1.05,mo if t<L[4][0] else .3+.3*abs(sin(t*5)),bl if t>L[1][1] or t<L[1][0] else max(bl,.45),'sad' if L[1][0]-.3<t<L[1][1] else 'happy',t*3,-1,False,-.5,-.6)
    water_front(c,t)
    if t>L[4][0]:
        for i in range(6):
            q=((t-L[4][0])*.45+i*.17)%1;heart(c,960+90*sin(i*2.1+q*3),620-330*q,26+10*(i%3),RED,(1-q))
def heart(c,x,y,s,k,a=1):
    c.save();c.translate(x,y);c.scale(s,s);col(c,k,a);c.move_to(0,.9);c.curve_to(-1.5,-.1,-1,-1.1,-.45,-.95);c.curve_to(-.1,-.9,0,-.6,0,-.45);c.curve_to(0,-.6,.1,-.9,.45,-.95);c.curve_to(1,-1.1,1.5,-.1,0,.9);c.fill();c.restore()
NUM='१२३४५'
def count(c,t,L,sp,bl):
    world(c,t);bank(c,t);n=sum(t>=L[i+1][0] for i in range(5));mo=0
    lt=t-L[n][0] if n else 9
    monkey(c,*SEAT,1.12,.5 if n and lt<.5 else 0,bl,.5,2.4-1.4*eo(lt/.25) if lt<.8 else 2.3,'happy',.6,.5,0,t*2.5,item=lt>.5 and n<5)
    if n and lt<.62:
        q=lt/.62;jam(c,945+(830-945)*q,350+430*q*q,1.7);mo=cl(1.2-abs(q-.8)*2)
    croc(c,1250,820+6*sin(t*2),1.05,max(mo,.5 if t>L[6][0] else 0),bl,'happy',t*3,-1,False,-.5,-.7);water_front(c,t)
    for i in range(n):
        b=back((t-L[i+1][0])/.4);x=1080+i*165;c.save();c.translate(x,495);c.scale(max(b,.01)*(1.15 if i==n-1 and n<5 else 1),max(b,.01)*(1.15 if i==n-1 and n<5 else 1))
        fe(c,0,0,68,84,PUR,.08);fe(c,-24,-42,11,18,WH,.4,.45);text(c,NUM[i],0,42,112,CR,'Poppins');c.restore()
def home(c,t,L,sp,bl):
    world(c,t,True)
    # home: reed hut on far bank
    col(c,(.55,.33,.25));c.move_to(1180,800);c.curve_to(1400,740,1750,740,1920,760);c.line_to(1920,860);c.line_to(1180,850);c.fill()
    col(c,(.80,.50,.24));rr(c,1470,560,300,220,20);c.fill();col(c,INK);rr(c,1575,640,95,140,46);c.fill()
    col(c,(.93,.68,.30));c.move_to(1420,585);c.line_to(1620,410);c.line_to(1820,585);c.close_path();c.fill()
    c.set_line_width(5);col(c,BRN2)
    for i in range(9): c.move_to(1620,425);c.line_to(1440+i*45,580)
    c.stroke()
    for i in range(9): line(c,[(60+i*46,900),(66+i*46,800),(60+i*46+10*sin(t+i),700-(i%3)*40),(74+i*46+16*sin(t+i),640-(i%3)*40)],9,(.20,.36,.26))
    w=t>L[1][0]
    x=ss(t/2.5)
    croc(c,470-560*(1-x),850+6*sin(t*2),.85,sp('C'),bl,'sad' if t>L[1][0]+4 else 'happy',t*3,1,False,-.4,0)
    croc(c,1500,850+6*sin(t*2+1),.85,sp('W'),bl,'cross' if t>L[2][0] else 'happy',t*3+1,-1,True,-.4,0)
    water_front(c,t,0,846,True,False)
    if t<L[1][0]+2.2:
        for j in range(4): jam(c,930+j*38,822+4*sin(t*2+j)-(j%2)*14,1.3)
    a=ss((t-L[1][0]-5.2)/.4)*(1-ss((t-L[1][1]-.2)/.3))
    if a>0:
        for r,x,y in((13,1290,690),(20,1240,625)): fe(c,x,y,r*a,r*a,CR)
        fe(c,1060,430,250*a,165*a,CR);heart(c,1160,440,62*a*(1+.08*sin(t*7)),RED)
        c.save();c.translate(960,520);c.scale(a*.62,a*.62);monkey(c,0,0,1,0,bl);c.restore()
    if t>L[3][0]+3.2:
        q=ss((t-L[3][0]-3.2)/.4);fe(c,690,680,14*q,14*q,CR);fe(c,730,620,22*q,22*q,CR);fe(c,810,470,165*q,115*q,CR);text(c,'?',810,535,190*q+1,RED)
def invite(c,t,L,sp,bl):
    world(c,t);bank(c,t);j=t-L[1][1]+.1;x=1250
    mo='sad' if t<L[0][1] else 'happy'
    seat=(1240,765+6*sin(t*2))
    if j<=0: mk=lambda:monkey(c,*SEAT,1.12,sp('M'),bl,.5+1.8*(t>L[1][0]),.5+1.8*(t>L[1][0]),'happy',.7,.6,.03*sin(t*8)*(t>L[1][0]),t*2.5)
    else:
        q=cl(j/.7);X=SEAT[0]+(seat[0]-SEAT[0])*q;Y=SEAT[1]+(seat[1]-SEAT[1])*q-330*q*(1-q)
        mk=lambda:monkey(c,X,Y,1.12-.12*q,.5 if q<1 else 0,bl,2.4-1.6*(q==1),2.4-1.6*(q==1),'happy',0,0,0,t*5,'jump' if q<1 else 'sit')
    if j>0: croc(c,x,820+6*sin(t*2)+18*sin(cl((j-.7)/.4)*pi),1.05,sp('C'),bl,'happy',t*3,-1,False,-.5,-.5);mk()
    else: mk();croc(c,x,820+6*sin(t*2),1.05,sp('C'),bl,'happy',t*3,-1,False,-.5,-.7)
    water_front(c,t);splash(c,1240,830,j-.68)
def ride(c,t,L,sp,bl):
    turn=ss((t-L[6][0]-2.2)/1.2);spd=(t*70)%W
    put(c,SKY['day']);river(c,t*1.3)
    cx=960;f=1 if turn<.5 else -1
    y=820+8*sin(t*2)
    scared=L[1][0]+3<t<L[2][0]+3.;think=L[2][0]+3.<=t<L[4][0];plan=t>=L[4][0]
    z=1.0+.22*ss((t-L[1][1])/1.5)*(1-ss((t-L[4][0]+.4)/1.2))
    c.save();c.translate(960,600);c.scale(z,z);c.translate(-960,-600)
    sq=abs(1-2*turn);c.translate(cx,0);c.scale(max(sq,.08),1);c.translate(-cx,0)
    croc(c,cx,y,1.15,sp('C'),bl,'sad' if t<L[4][0]+2 else 'happy',t*3,f,False,.7 if t<L[4][0]+4 else -.3,-.5)
    br=1+.05*sin(cl((t-L[2][0]-2)/2.6)*pi) if t>L[2][0] else 1
    aL,aR=.5,.5
    if think: aR=2.2+.1*sin(t*6)
    if scared: aL=aR=2.55
    if L[4][0]<t<L[4][0]+1.5: aL=aR=1.5
    if t>L[4][0]+3: aR=1.3+.4*sin(t*4)
    monkey(c,cx,y-58,1.05*br,sp('M'),bl if not(L[2][0]+1.8<t<L[2][0]+3.6) else 1,aL,aR,'scared' if scared else 'think' if think else 'happy',(.3 if scared else .6*sin(t)) if not plan else 0,-.7 if think else .4 if scared else 0,.05*sin(t*20) if scared and t<L[2][0]+1.6 else 0,t*3)
    c.restore()
    water_front(c,t*1.3,0,832,False,False)
    q=ss((t-L[3][0])/.4)*(1-ss((t-L[4][0]+.3)/.3))
    if q>0:
        fe(c,1105,395,13*q,13*q,CR);fe(c,1132,345,20*q,20*q,CR);fe(c,1230,190,190*q,130*q,CR);text(c,'?',1230,262+4*sin(t*4),230*q+1,RED)
    q=ss((t-L[4][0]-3)/.4)*(1-ss((t-L[5][0]-1)/.4))
    if q>0:
        fe(c,1105,395,13*q,13*q,CR);fe(c,1132,345,20*q,20*q,CR);fe(c,1230,190,190*q,130*q,CR)
        c.save();c.translate(1230,190);c.scale(q,q);line(c,[(-20,95),(-14,40),(-20,20),(-16,0)],26,BRN2);fe(c,-16,-30,92,56,LEAF);heart(c,30,-20,34*(1+.08*sin(t*7)),RED);c.restore()
    if t<L[0][1]+1:
        for i in range(4): 
            q=(t*.5+i*.25)%1;c.set_line_width(5);col(c,CR,.5*(1-q));ell(c,960,870,330+q*260,24+q*30);c.stroke()
def back_s(c,t,L,sp,bl):
    world(c,t);bank(c,t);arr=ss(t/2.2);x=1250+(1-arr)*800
    j=t-(L[0][0]+3.2);y=820+6*sin(t*2)
    sorry=t>L[1][0]+3
    if j<=0: croc(c,x,y,1.05,0,bl,'happy',t*3,-1,False,-.5,-.4);monkey(c,x-10,y-55,1,0,bl,.6,.6,'happy',-.6,0,0,t*3)
    else:
        q=cl(j/.95);X=x-10+(SEAT[0]-x+10)*q;Y=y-55+(SEAT[1]-y+55)*q-520*q*(1-q)
        croc(c,x,y+20*sin(cl(j/.4)*pi),1.05,max(sp('C'),.8*(1-cl(abs(j-1)/.9))),bl if not sorry else max(bl,.3),'sad' if j>1.8 else 'happy',t*3,-1,False,-.5,-.8)
        m='cross' if L[1][0]<t<L[2][0]+1 else 'happy'
        hand=1.55 if L[1][0]<t<L[1][0]+3.3 else .5
        monkey(c,X,Y,1+.12*q,.7 if q<1 else sp('M'),bl,2.6 if q<1 else .5,2.6 if q<1 else (2.2+.3*sin(t*7) if t>L[3][0] and t<L[3][0]+1.6 else .9),m,.7,.6,-.5*sin(q*pi) if q<1 else 0,t*4,'jump' if q<1 else 'sit')
        if L[1][0]<t<L[1][0]+3.6: heart(c,SEAT[0],SEAT[1]-88,24*(1+.15*sin(t*8)),RED)
    water_front(c,t);splash(c,x,830,j-.02,1.2)
    k=t-L[3][1]
    if k>.05: 
        q=cl(k/.7);
        if q<1: jam(c,930-100*0+(x-440-930)*q,380+400*q*q,1.6)
def outro(c,t,L,sp,bl):
    treeS(c,t,sp('T'),bl,(0,0))
    for i,(t0,t1,xx) in enumerate(((L[1][0],L[3][0]-.2,330),(L[2][0],L[3][0]-.2,1590))):
        q=back((t-t0)/.5)*(1-ss((t-t1)/.3))
        if t>t0 and q>.01:
            c.save();c.translate(xx,620);c.scale(q,q);fe(c,0,0,250,250,CR);dashes(c,0,0,228,228,0,RED if i else TE,44,7,18)
            if i==0:
                b=.5-.5*cos((t-t0)*1.6);monkey(c,0,150,1.12+.05*b,0,1,.5,.5,'happy',0,0,0,t*2)
                for s in(-1,1): line(c,[(s*(110+30*b),-60),(s*(130+30*b),-80),(s*(150+30*b),-40),(s*(172+30*b),-60)],8,TE)
            else:
                monkey(c,-95,120,.74,0,bl,.5,1.5,'happy',.6,0,0,t*2)
                c.save();ell(c,0,0,226,226);c.clip();croc(c,205,95,.62,0,bl,'happy',t*2,-1,False,-.5,0);c.restore();heart(c,0,-120,34*(1+.1*sin(t*6)),RED)
            c.restore()
    if t>L[3][0]:
        q=back((t-L[3][0])/.6);k=t-L[3][0]
        for i,(x,kk) in enumerate(((330,(.55,.72,.24)),(1590,(.55,.72,.24)))):
            c.save();c.translate(x,760);c.rotate(.06*sin(t*2+i));leaf(c,0,0,330*q,0,kk,(.20,.48,.24));text(c,'?',0,-120,170*q+1,CR);c.restore()
        w=ss((t-L[3][0]-3)/.5)
        if w>0: 
            c.save();c.translate(960,915+(1-w)*200);col(c,RED);rr(c,-330,-80,660,150,40);c.fill();text(c,'कहानी पेड़',0,40,150,CR);c.restore()
F=dict(intro=intro,river=river_s,meet=meet,count=count,home=home,invite=invite,ride=ride,back=back_s,outro=outro)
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
