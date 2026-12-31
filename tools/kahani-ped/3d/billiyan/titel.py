import cairocffi as C;from schrift import text
s=C.ImageSurface(C.FORMAT_ARGB32,1920,1080);c=C.Context(s)
print(text(c,'दो बिल्लियाँ और बंदर',960,930,140,(1,.97,.86,1),(.36,.10,.45,1),16,(.12,.03,.18,.45)))
s.write_to_png('titel.png')
