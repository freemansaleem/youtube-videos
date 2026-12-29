import cairocffi as C;from schrift import text
s=C.ImageSurface(C.FORMAT_ARGB32,1920,1080);c=C.Context(s)
print(text(c,'नीला सियार',960,945,150,(1,.97,.86,1),(.07,.13,.45,1),16,(.03,.06,.25,.45)))
s.write_to_png('titel.png')
