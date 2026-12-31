import cairocffi as C,sys;from PIL import Image,ImageEnhance;from schrift import text
i=Image.open(sys.argv[1]).convert('RGB').resize((1280,720),3);i=ImageEnhance.Color(i).enhance(1.30);i=ImageEnhance.Contrast(i).enhance(1.10);i=ImageEnhance.Brightness(i).enhance(1.08);i.save('bg.png')
s=C.ImageSurface.create_from_png('bg.png');c=C.Context(s)
g=C.RadialGradient(290,150,20,290,150,420);g.add_color_stop_rgba(0,1,.95,.6,.55);g.add_color_stop_rgba(1,1,.9,.5,0);c.set_source(g);c.paint()
print(text(c,'मेरी',190,142,150,(1,.98,.90,1),(.36,.08,.50,1),17,(.1,0,.15,.45),-.05),text(c,'रोटी!',492,128,160,(1,.85,.10,1),(.76,.10,.08,1),18,(.15,0,0,.45),-.05))
s.write_to_png('t.png');Image.open('t.png').convert('RGB').save('do-billiyan-aur-bandar.jpg',quality=93)
