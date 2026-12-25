from r import *
import art
def avatar(n=800):
    s=C.ImageSurface(C.FORMAT_RGB24,n,n);c=C.Context(s);c.scale(n/800,n/800);col(c,(.99,.80,.45));c.paint()
    dashes(c,400,400,372,372,0,RED,40,9,22)
    col(c,BRN);c.move_to(170,800);c.curve_to(235,700,225,560,240,240);c.line_to(560,240);c.curve_to(575,560,565,700,630,800);c.fill()
    tree_face(c,400,455,1.35,.75,0,0,0);canopy(c,400,205,330,155,120,4,78);return s
def banner():
    s=C.ImageSurface(C.FORMAT_RGB24,2560,1440);c=C.Context(s);c.scale(1.3334,1.3334);put(c,SKY['intro']);col(c,(.80,.55,.28));c.move_to(0,760);c.curve_to(600,700,1300,700,1920,760);c.line_to(1920,1080);c.line_to(0,1080);c.fill()
    c.identity_matrix()
    c.save();c.translate(2010-150,560);c.scale(.62,.62)
    c.restore()
    canopy(c,1280,250,1500,210,360,4,95)
    col(c,CR);rr(c,440,490,1680,460,60);c.fill();c.set_line_width(8);col(c,RED);c.set_dash([26,20]);rr(c,462,512,1636,416,46);c.stroke();c.set_dash([])
    text(c,'कहानी पेड़',1270,745,235,RED);text(c,'हर पत्ती पर एक कहानी',1270,865,92,TE)
    monkey(c,680,880,1.12,.5,0,.5,2.4,'happy',.3,0,0,1,item=True)
    c.save();rr(c,470,520,1620,400,40);c.clip();croc(c,1885,850,.40,.5,0,'happy',1,-1,False,-.4,-.2);c.restore();return s
def thumb():
    s=C.ImageSurface(C.FORMAT_RGB24,1280,720);c=C.Context(s);c.scale(2/3,2/3);put(c,SKY['day']);river(c,1,800)
    croc(c,1130,850,1.75,.9,0,'happy',1,-1,False,-.3,-.6);monkey(c,1200,745,1.55,.9,0,2.5,2.5,'scared',-.4,.5,0,1)
    c.save();c.rectangle(0,850,W,H);c.clip();river(c,1.4,868,.95);c.restore()
    col(c,RED);rr(c,50,50,760,400,50);c.fill();text(c,'दिल पेड़',430,215,168,CR);text(c,'पर है?',430,395,168,CR)
    return s
avatar().write_to_png('Kahani Ped Kanalbild.png');banner().write_to_png('Kahani Ped Banner.png');thumb().write_to_png('Bandar aur Magarmachh Thumbnail.png')
p=C.ImageSurface(C.FORMAT_RGB24,1300,1130);c=C.Context(p);c.set_source_rgb(.9,.9,.9);c.paint()
for x,y,n in((20,20,360),(400,20,98),(400,140,48)):
    c.save();c.arc(x+n/2,y+n/2,n/2,0,7);c.clip();put(c,avatar(n),x,y);c.restore()
b=banner();c.save();c.translate(520,20);c.scale(.29,.29);put(c,b);c.set_source_rgb(0,.6,1);c.set_line_width(4);c.rectangle(507,508.5,1546,423);c.stroke();c.restore()
c.translate(200,450);c.scale(.75*.9,.75*.9);put(c,thumb());p.write_to_png('p.png')
