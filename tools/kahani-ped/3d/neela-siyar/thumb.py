import cairocffi as C,math;from PIL import Image,ImageEnhance;from schrift import text
i=Image.open('../kino-bild/gross.png').convert('RGB');i=ImageEnhance.Color(i).enhance(1.38);i=ImageEnhance.Contrast(i).enhance(1.10);i=ImageEnhance.Brightness(i).enhance(1.06);i.save('bg.png')
s=C.ImageSurface.create_from_png('bg.png');c=C.Context(s)
g=C.RadialGradient(290,340,20,290,340,520);g.add_color_stop_rgba(0,1,.93,.55,.55);g.add_color_stop_rgba(1,1,.9,.5,0);c.set_source(g);c.paint()
print(text(c,'नीला',290,205,205,(1,.98,.90,1),(.05,.13,.55,1),20,(0,0,.15,.45),-.05),text(c,'राजा?',300,470,205,(1,.83,.10,1),(.72,.08,.10,1),20,(.15,0,0,.45),-.05))
s.write_to_png('t.png');Image.open('t.png').convert('RGB').save('neela-siyar.jpg',quality=93)
