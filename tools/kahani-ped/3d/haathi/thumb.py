import cairocffi as C,sys;from PIL import Image,ImageEnhance;from schrift import text
i=Image.open(sys.argv[1]).convert('RGB').resize((1280,720),3);i=ImageEnhance.Color(i).enhance(1.28);i=ImageEnhance.Contrast(i).enhance(1.12);i=ImageEnhance.Brightness(i).enhance(1.10);i.save('bg.png')
s=C.ImageSurface.create_from_png('bg.png');c=C.Context(s)
g=C.RadialGradient(330,110,20,330,110,430);g.add_color_stop_rgba(0,1,.96,.65,.75);g.add_color_stop_rgba(1,1,.92,.5,0);c.set_source(g);c.paint()
print(text(c,'बड़ी',160,128,142,(1,.98,.90,1),(.10,.16,.52,1),18,(.02,.05,.2,.45),-.05),text(c,'मदद!',496,112,156,(1,.85,.08,1),(.80,.05,.30,1),19,(.2,0,.05,.45),-.05))
s.write_to_png('t.png');Image.open('t.png').convert('RGB').save('haathi-aur-chuhe.jpg',quality=93)
