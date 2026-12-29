import cairocffi as C,pangocffi as P,pangocairocffi as PC
def text(c,s,cx,cy,size,fill,edge=None,ew=0,shadow=None,rot=0):
    l=PC.create_layout(c);l.text=s;f=P.FontDescription();f.family='Khand';f.weight=P.Weight.BOLD;f.size=P.units_from_double(size);l.font_description=f
    ink,_=l.get_extents();u=P.units_to_double;w,h,x,y=u(ink.width),u(ink.height),u(ink.x),u(ink.y)
    c.save();c.translate(cx,cy);c.rotate(rot);c.translate(-w/2-x,-h/2-y);c.set_line_join(C.LINE_JOIN_ROUND)
    if shadow:c.save();c.translate(0,size*.05);PC.layout_path(c,l);c.set_source_rgba(*shadow);c.set_line_width(ew*2+4);c.stroke_preserve();c.fill();c.restore()
    if edge:c.new_path();PC.layout_path(c,l);c.set_source_rgba(*edge);c.set_line_width(ew*2);c.stroke()
    c.new_path();PC.layout_path(c,l);c.set_source_rgba(*fill);c.fill();c.restore();return w,h
