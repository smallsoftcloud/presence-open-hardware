# Copyright (c) 2026 Smallsoft Pty Ltd
# Original concept and design: Smallsoft Pty Ltd
# SPDX-License-Identifier: CERN-OHL-P-2.0
"""Presence V0.2 – universal hardware folio engineering fit model, mm.
No released latch, screw, pad chemistry, electronic enclosure, battery or safety design.
A1, A2, A3, A4, A5, A6 are modelled solids; use dummy phones first.
"""
from pathlib import Path
import json, csv, itertools, math
import cadquery as cq
import ezdxf
from ezdxf import units
R=Path(__file__).parent; C=R/'cad';C.mkdir(exist_ok=True)
V=R/'validation';V.mkdir(exist_ok=True)
WMIN,WMAX=64.,86.; HMIN,HMAX=135.,175.; TMIN,TMAX=6.5,14.
F=15.; Y0=8.; AX=-58.5; AZ=21.7
# Each window 80 x 28; one can be uncovered, others are captured from inside.
WINDOWS=[14.,49.,84.,119.,154.]
def box(x1,x2,y1,y2,z1,z2):
 return cq.Solid.makeBox(x2-x1,y2-y1,z2-z1,cq.Vector(x1,y1,z1))
def cyly(x,y,z,r,l):return cq.Solid.makeCylinder(r,l,cq.Vector(x,y,z),cq.Vector(0,1,0))
def cylz(x,y,z,r,l):return cq.Solid.makeCylinder(r,l,cq.Vector(x,y,z),cq.Vector(0,0,1))
def fuse(parts):
 s=parts[0]
 for t in parts[1:]:s=s.fuse(t)
 return s.clean()
def slot(x1,x2,y,r,z0,z1):
 return fuse([box(x1,x2,y-r,y+r,z0,z1),cylz(x1,y,z0,r,z1-z0),cylz(x2,y,z0,r,z1-z0)])
def slot_y(x,y1,y2,r,z0,z1):
 return fuse([box(x-r,x+r,y1,y2,z0,z1),cylz(x,y1,z0,r,z1-z0),cylz(x,y2,z0,r,z1-z0)])
def base():
 q=[box(-54.5,-50.5,-18,190,-3,17.5),box(50.5,54.5,-18,190,-3,17.5)]
 # rear straps below the screen & lower electronics pocket floor, open back
 q += [box(-54.5,54.5,-18,1,-3,0),box(-54.5,54.5,16,28,-3,0),box(-54.5,54.5,65,77,-3,0),box(-54.5,54.5,189,190,-3,0),
       box(-50.5,-46.5,140,189,-3,0),box(46.5,50.5,140,189,-3,0),
       box(-50.5,50.5,-18,-16,0,17.5)]
 # Bottom mounting support: two small ledges outside bottom USB/speaker opening.
 q += [box(-54.5,-46.5,1,7.2,-3,0),box(46.5,54.5,1,7.2,-3,0)]
 # Transfer crossbar load into rails; lower bar may be anchored at x +/-48.7.
 q += [box(-54.5,-46.5,-1,8,-3,0),box(46.5,54.5,-1,8,-3,0)]
 # Hinge barrels integral with base, separated axially from cover barrels.
 for y1,y2 in [(5,20),(75,90),(150,165)]:
  q += [cyly(AX,y1,AZ,3,y2-y1),box(AX-1,-50.5,y1,y2,16.5,17.5),box(AX-1,-55.5,y1,y2,16.5,AZ)]
 # Side latch module mounting pad (not yet selected).
 q += [box(53.5,62.5,78,112,-3,0)]
 b=fuse(q)
 for y1,y2 in [(5,20),(75,90),(150,165)]:b=b.cut(cyly(AX,y1-.1,AZ,1.4,y2-y1+.2))
 for x in [-48.7,48.7]:
  b=b.cut(slot_y(x,145.9,185.9,1.25,-4,1))
  b=b.cut(cylz(x,4.1,-4,1.25,5))
 for y in [84,106]:b=b.cut(cylz(58.5,y,-4,1.3,5))
 return b.clean()
def bar(top=0.):
 # Bar Y=2..7.2 fixed lower / top +.8..+6 variable.
 y1=2+top;y2=7.2+top;yc=4.6+top
 q=box(-50.3,50.3,y1,y2,.2,3.2)
 for sg in [-1,1]:q=q.cut(slot(*sorted([sg*34.3,sg*45.3]),yc,1.2,-1,4))
 # Guide holes center y=4.1 or relative to upper stop +3.3.
 for x in [-48.7,48.7]:q=q.cut(cylz(x,4.1+top,-1,1.25,5))
 return q.clean()
def jaw(w,h,sg,top=False):
 # Width adjustment ±11 mm from smallest to largest. Y extent outside phone frame.
 x=w/2;ya=Y0+h
 if not top:
  a,b,c,d=3.,7.2,3.,20.
 else:
  a,b,c,d=ya+.8,ya+5,ya-12,ya+5
 shapes=[box(x+.8,x+3.8,c,d,3.4,16),box(x-3,x+3.8,a,b,3.4,16)]
 # top end y of jaw based on bar y=top+.8; lower y=4..7.2.
 s=fuse(shapes)
 # Slot fastener reference holes, not released hardware: M2-ish interface.
 yy=(4.6 if not top else ya+3.4)
 # Bore only within outer side jaw boss.
 s=s.cut(cylz(x+2.3,yy,3.,1.0,4.3)).clean()
 if sg<0:s=s.mirror("YZ")
 return s
def guard():
 q=[box(-54.5,54.5,-18,190,18,20.5)]
 for a,b in [(22,37),(92,107),(167,182)]:
  q += [cyly(AX,a,AZ,3,b-a),box(AX,-54.,a,b,18,20.5),box(AX-1.5,-54,a,b,18.5,21)]
 q += [box(54,60.5,86,104,18,20.5)]
 s=fuse(q)
 for a,b in [(22,37),(92,107),(167,182)]:s=s.cut(cyly(AX,a-.1,AZ,1.4,b-a+.2))
 for y in WINDOWS:
  s=s.cut(box(-40,40,y,y+28,17.9,20.6))
  for x in [-43,43]:s=s.cut(cylz(x,y+14,17.9,1.1,2.8))
 # Reserved latch keeper slot - final selected actuator determines geometry.
 s=s.cut(box(56,59.4,92,98.5,17.9,20.6))
 return s.clean()
def tile(y):
 s=fuse([box(-39.8,39.8,y+.2,y+27.8,18,20.5),box(-45,45,y-1,y+29,17,18)])
 for x in [-43,43]:s=s.cut(cylz(x,y+14,16.9,1.1,1.3))
 return s.clean()
def pin():return cyly(AX,4,AZ,1.25,179)
def phone(w,h,t):return box(-w/2,w/2,Y0,Y0+h,F-t,F)
def pad(w,t,y):
 thickness=F-t
 # v0.2 uses shim blocks to set front plane; no springs exert force on screen.
 return box(-w/2+4,w/2-4,y,y+8,0,thickness)
def pose(w,h,t,open_window=0):
 topoff=Y0+h+.8-2
 return dict(base=base(),bottom_bar=bar(),top_bar=bar(topoff),guard=guard(),pin=pin(),
             jaws=[jaw(w,h,sg,up) for up in [False,True] for sg in [-1,1]],
             tiles=[tile(y) for i,y in enumerate(WINDOWS) if i!=open_window],pads=[pad(w,t,18),pad(w,t,67)],
             phone=phone(w,h,t))
def export(s,path,stl=False):
 assert s.isValid(),path
 assert len(s.Solids())==1,(path,len(s.Solids()))
 cq.exporters.export(s,str(path)+'.step')
 if stl:cq.exporters.export(s,str(path)+'.stl',tolerance=.07,angularTolerance=.12)
def volume(a,b):return a.intersect(b).Volume()
def validate(w,h,t,p):
 ph=p['phone'];fixed=[p['base'],p['bottom_bar'],p['top_bar'],*p['jaws']]
 cover=[p['guard'],*p['tiles']]
 hard=[*fixed,*cover,p['pin']]
 max_phone=max(volume(x,ph) for x in hard)
 max_closed=max(volume(a,b) for a,b in itertools.combinations(hard,2))
 if max_closed>1e-4:
  for i,j in itertools.combinations(range(len(hard)),2):
   v=volume(hard[i],hard[j])
   if v>1e-4: print('COLLISION',w,h,t,i,j,v,flush=True)
 assert max_phone<1e-4 and max_closed<1e-4,(w,h,t,max_phone,max_closed)
 # check rear shim reference: no collision with nominal phone, no hard frame.
 for shim in p['pads']:
  assert volume(shim,ph)<1e-4
 # guard + tiles rotate as unit, no undimensioned actual actuator/latch.
 moving=cq.Compound.makeCompound(cover);ref=cq.Compound.makeCompound(fixed+[ph])
 checks=[]
 for deg in [5,15,30,45,60,90,100]:
  rot=moving.rotate((AX,0,AZ),(AX,1,AZ),-deg)
  v=volume(rot,ref);checks.append((deg,round(v,6)));assert v<1e-4,(w,h,t,deg,v)
 return {'w':w,'h':h,'t':t,'max_closed_interference_mm3':round(max_closed,6),'phone_interference_mm3':round(max_phone,6),'opening_angles_deg_intersection_mm3':checks,'shim_mm':F-t}
def assembly(p,filename):
 a=cq.Assembly(name='PRESENCE-v0.2')
 for n in ['base','bottom_bar','top_bar','guard','pin']:
  a.add(p[n],name=n,color=cq.Color(.24,.21,.18) if n in ['base','guard'] else cq.Color(.68,.68,.68))
 for n in ['jaws','tiles','pads']:
  for i,s in enumerate(p[n]):
   a.add(s,name=n+'_'+str(i),color=cq.Color(.44,.31,.22) if n=='tiles' else cq.Color(.58,.62,.60))
 a.save(str(filename))
def dxf():
 doc=ezdxf.new('R2010');doc.units=units.MM
 for n,col in [('BASE',7),('GUARD',3),('PHONE',8),('SLOT',1),('DIMS',5),('TEXT',7)]:doc.layers.new(n,dxfattribs={'color':col})
 m=doc.modelspace()
 def rect(x1,y1,x2,y2,l):m.add_lwpolyline([(x1,y1),(x2,y1),(x2,y2),(x1,y2)],close=True,dxfattribs={'layer':l})
 def text(t,x,y,h=2.5):m.add_text(t,dxfattribs={'height':h,'insert':(x,y),'layer':'TEXT'})
 def ln(a,b):m.add_line(a,b,dxfattribs={'layer':'DIMS'})
 def hd(x1,x2,orig,y,label):
  for x in [x1,x2]:ln((x,orig),(x,y))
  ln((x1,y),(x2,y));text(label,(x1+x2)/2-7,y+1,2.3)
 def vd(y1,y2,orig,x,label):
  for y in [y1,y2]:ln((orig,y),(x,y))
  ln((x,y1),(x,y2));text(label,x+1,(y1+y2)/2,2.3)
 text('PRESENCE v0.2 UNIVERSAL FOLIO / FIT-CHECK / mm 1:1 model space',-60,220,3)
 text('MAX H175 W86 T14 / MIN H135 W64 T6.5. PHONE BOTTOM Y8; FRONT Z15.',-60,212,2.5)
 rect(-54.5,-18,54.5,190,'GUARD');rect(54,86,60.5,104,'GUARD')
 for a,b in [(5,20),(75,90),(150,165),(22,37),(92,107),(167,182)]:rect(AX-3,a,AX+3,b,'BASE')
 for y in WINDOWS:
  rect(-40,y,40,y+28,'SLOT')
  for x in [-43,43]:m.add_circle((x,y+14),1.1,dxfattribs={'layer':'SLOT'})
 rect(56,92,59.4,98.5,'SLOT')
 rect(-43,8,43,183,'PHONE');rect(-32,8,32,143,'PHONE')
 hd(-61.5,62.5,190,203,'124.00 overall rigid')
 vd(-18,190,-54.5,-73,'208.00')
 hd(-40,40,182,197,'80.00 x 28.00 call window x5')
 # separate carrier view (translation x+175)
 o=175
 for a,b in [(-54.5,-50.5),(50.5,54.5)]:rect(a+o,-18,b+o,190,'BASE')
 for y1,y2 in [(-18,1),(16,28),(65,77),(189,190)]:rect(-54.5+o,y1,54.5+o,y2,'BASE')
 rect(-50.3+o,2,50.3+o,7.2,'BASE')
 for t in [143.8,183.8]:rect(-50.3+o,t,50.3+o,t+5.2,'BASE')
 for x in [-48.7,48.7]:
  rect(o+x-1.25,145.9,o+x+1.25,185.9,'SLOT')
 for w,h in [(64,135),(86,175)]:rect(-w/2+o,8,w/2+o,8+h,'PHONE')
 text('CARRIER: telescoping top bar travel 40.00; side jaw travel 11.00 each',o-57,201,2.5)
 doc.saveas(str(C/'P02-universal-layout.dxf'))
def main():
 tmp=pose(75,155,10,0)
 for n in ['base','guard','pin','bottom_bar']:
  export(tmp[n],C/('P02-'+n),n!='pin')
 export(bar(),C/'P02-sliding-top-bar',True) # same geometry at Y2; translates in assembly
 export(jaw(64,135,1,False).translate((-32,0,0)),C/'P02-jaw-bottom-right-reference',True)
 export(jaw(64,135,-1,False).translate((32,0,0)),C/'P02-jaw-bottom-left-reference',True)
 export(jaw(64,135,1,True).translate((-32,-143,0)),C/'P02-jaw-top-right-reference',True)
 export(jaw(64,135,-1,True).translate((32,-143,0)),C/'P02-jaw-top-left-reference',True)
 export(tile(WINDOWS[0]).translate((0,-WINDOWS[0],0)),C/'P02-call-window-blank-reference',True)
 out=[]
 # Check all 8 combinations of envelope corners with different window positions; one middle check.
 dims=list(itertools.product([WMIN,WMAX],[HMIN,HMAX],[TMIN,TMAX]))+[(75,155,10),(70.6,146.6,8.25),(77.6,162.8,8.2)]
 for i,(w,h,t) in enumerate(dims):
  p=pose(w,h,t,i%5); row=validate(w,h,t,p);out.append(row)
  print('PASS',i,w,h,t,flush=True)
  if i in (0,7,8):assembly(p,C/('P02-assembly-'+('min' if i==0 else 'max' if i==7 else 'nominal')+'.step'))
 # Exact rigid frame dimensional checks.
 b=tmp['base'].BoundingBox();g=tmp['guard'].BoundingBox()
 compound=cq.Compound.makeCompound([tmp['base'],tmp['guard'],tmp['pin']])
 bb=compound.BoundingBox()
 boxdims=[round(bb.xlen,3),round(bb.ylen,3),round(bb.zlen,3)]
 assert all(abs(a-b)<.02 for a,b in zip(boxdims,[124,208,27.7])),boxdims
 dxf()
 (V/'CAD-validation.json').write_text(json.dumps({'nominal_rigid_envelope_mm':boxdims,'fit_configurations':out},indent=2))
 with (V/'fit-range.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['W_mm','H_mm','T_mm','rear_shim_height_mm','result'])
  for x in out:w.writerow([x['w'],x['h'],x['t'],x['shim_mm'],'geometric PASS; no live fit validation'])
if __name__=='__main__':main()
