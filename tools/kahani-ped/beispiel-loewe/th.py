from r import *
s=C.ImageSurface(C.FORMAT_RGB24,1280,720);c=C.Context(s);c.scale(2/3,2/3);put(c,JG)
lion(c,1330,1120,2.05,1,0,'cross',2.3,2.3,-.5,.1,0,1)
hare(c,600,1050,2.0,0,0,'happy',.6,1.5,.7,-.4,0,1)
col(c,RED);rr(c,50,50,740,390,50);c.fill();text(c,'राजा',420,215,175,CR);text(c,'कौन है?',420,392,165,CR)
s.write_to_png('Sher aur Khargosh Thumbnail.png')
