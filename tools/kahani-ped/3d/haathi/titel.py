import cairocffi as C;from schrift import text
s=C.ImageSurface(C.FORMAT_ARGB32,1920,1080);c=C.Context(s)
print(text(c,'हाथी और चूहे',960,920,165,(1,.97,.86,1),(.10,.16,.52,1),16,(.12,.03,.18,.45)))
s.write_to_png('titel.png')
