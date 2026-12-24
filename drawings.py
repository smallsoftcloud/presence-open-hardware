# Copyright (c) 2026 Smallsoft Pty Ltd
# Original concept and design: Smallsoft Pty Ltd
# SPDX-License-Identifier: CERN-OHL-P-2.0
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A3,landscape
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor,white
import math
R=Path(__file__).parent;D=R/'drawings';D.mkdir(exist_ok=True);c=canvas.Canvas(str(D/'Presence-v0.2-Mechanical-Drawings.pdf'),pagesize=landscape(A3),invariant=1)
c.setTitle('PRESENCE v0.2 Universal folio - engineering fit drawings')
c.setAuthor('Smallsoft Pty Ltd');c.setCreator('Presence hardware design')
ink=HexColor('#263439');dim=HexColor('#397283');skin=HexColor('#DDC6A9');base=HexColor('#D8DCDD');tile=HexColor('#9CAFA9');red=HexColor('#934E38')
def rect(x,y,w,h,fill=None,stroke=ink,dash=None):
 c.setStrokeColor(stroke);c.setLineWidth(.45);c.setDash(dash or [])
 if fill:c.setFillColor(fill)
 c.rect(x*mm,y*mm,w*mm,h*mm,stroke=1,fill=bool(fill));c.setDash([])
def line(a,b,d,e,col=ink,width=.4,dash=None):
 c.setStrokeColor(col);c.setLineWidth(width);c.setDash(dash or []);c.line(a*mm,b*mm,d*mm,e*mm);c.setDash([])
def circ(x,y,r,fill=None,stroke=ink):
 c.setStrokeColor(stroke);c.setLineWidth(.4)
 if fill:c.setFillColor(fill)
 c.circle(x*mm,y*mm,r*mm,fill=bool(fill),stroke=1)
def text(x,y,s,size=8,col=ink,bold=False,center=False):
 c.setFillColor(col);c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
 (c.drawCentredString if center else c.drawString)(x*mm,y*mm,s)
def arrow(x,y,ang):
 a=1.6;b=.55
 for ss in [-1,1]:line(x,y,x+a*math.cos(ang)+ss*b*math.sin(ang),y+a*math.sin(ang)-ss*b*math.cos(ang),dim,.35)
def hd(x1,x2,origin,y,s):
 for x in [x1,x2]:line(x,origin,x,y+1.3,dim,.3)
 line(x1,y,x2,y,dim,.3);arrow(x1,y,0);arrow(x2,y,math.pi);text((x1+x2)/2,y+1,s,7.5,dim,center=True)
def vd(y1,y2,origin,x,s):
 for y in [y1,y2]:line(origin,y,x+1.3,y,dim,.3)
 line(x,y1,x,y2,dim,.3);arrow(x,y1,math.pi/2);arrow(x,y2,-math.pi/2)
 c.saveState();c.translate((x-1)*mm,((y1+y2)/2)*mm);c.rotate(90);c.setFillColor(dim);c.setFont('Helvetica',7.5);c.drawCentredString(0,0,s);c.restoreState()
def header(num,name,sub,scale='1:1'):
 rect(8,8,404,281)
 text(14,280,'PRESENCE  /  V0.2',19,bold=True);text(255,280,'ENGINEERING FIT MODEL / NOT FOR PRODUCTION',10,red,bold=True)
 text(14,274,'Original concept and design: Smallsoft Pty Ltd | CERN-OHL-P-2.0',8.2)
 text(14,269,name,13,bold=True);text(14,260,sub,8.6)
 line(8,253,412,253);line(8,20,412,20)
 text(14,12,'UNITS mm  |  PRINT A3 AT 100%  |  SCALE '+scale+' AS MARKED  |  DO NOT SCALE UNMARKED FEATURES',8)
 text(326,12,'2026-12-24  /  SHEET '+str(num).zfill(2)+'/06',9,bold=True)
WIN=[14,49,84,119,154];AX=-58.5;AZ=21.7
def front(cx,oy,w,h,open_slot,mode='guard',dimensions=True):
 R=lambda x,y,ww,hh,f=None,st=ink,da=None:rect(cx+x,oy+y,ww,hh,f,st,da)
 if mode in ['guard','base']:
  for a in [-54.5,50.5]:R(a,-18,4,208,base)
  R(-54.5,-18,109,19,base);R(-54.5,16,109,12,base);R(-54.5,65,109,12,base);R(-54.5,189,109,1,base)
  R(-50.3,2,100.6,5.2,base);R(-50.3,8+h+.8,100.6,5.2,base)
  # telescoping length slots
  for a in [-48.7,48.7]:
   R(a-1.25,145.9,2.5,40,None,dim,[2,2])
  for y1,y2 in [(5,20),(75,90),(150,165)]:R(AX-3,y1,6,y2-y1,base)
  R(53.5,78,9,34,base)
  for y in [84,106]:circ(cx+58.5,oy+y,1.3,white)
  R(-w/2,8,w,h,None,dim,[2,2])
  for sg in [-1,1]:
   x=w/2
   for top in (False,True):
    ya=8+h
    y1,y2,yy1,yy2=(ya-12,ya+5,ya+.8,ya+5) if top else (3,20,3,7.2)
    a,b=(x+.8,x+3.8) if sg>0 else (-x-3.8,-x-.8);R(a,y1,b-a,y2-y1,tile)
    a,b=(x-3,x+3.8) if sg>0 else (-x-3.8,-x+3);R(a,yy1,b-a,yy2-yy1,tile)
 if mode in ['guard','panel']:
  R(-54.5,-18,109,208,skin)
  for a,b in [(22,37),(92,107),(167,182)]:R(AX-3,a,-54-(AX-3),b-a,skin)
  R(54,86,6.5,18,skin);R(56,92,3.4,6.5,white,red)
  for i,y in enumerate(WIN):
   R(-40,y,80,28,white if i==open_slot else tile)
   text(cx,oy+y+12,'CALL ACCESS' if i==open_slot else 'CLOSED INSERT '+str(i+1),8,dim,center=True)
   for x in [-43,43]:circ(cx+x,oy+y+14,1.1,None,red)
  text(cx,oy-11,'MODE  /  5 min  /  10 min  /  START',7,ink,center=True)
  if mode=='guard':R(-w/2,8,w,h,None,dim,[2,2])
 if dimensions:
  hd(cx-61.5,cx+62.5,oy+190,oy+199,'124.00 RIGID (without leather)')
  vd(oy-18,oy+190,cx-54.5,cx-70,'208.00')
  if mode=='base':
   hd(cx-w/2,cx+w/2,oy+8+h,oy+8+h+8,f'{w:.2f} PHONE')
   vd(oy+8,oy+8+h,cx+w/2,cx+64,f'{h:.2f} PHONE')
  else:
   hd(cx-40,cx+40,oy+182,oy+188,'80.00 WINDOW')
   vd(oy+WIN[open_slot],oy+WIN[open_slot]+28,cx+40,cx+51,'28.00')
# sheet 1 both assembly configurations
header(1,'Assembly / minimum and maximum phone envelope','Same outer folio; adjust top stop and width jaws before use. Five selectable window positions, one open by default.')
front(91,46,64,135,0,'guard');front(251,46,86,175,4,'guard')
text(91,25,'MIN 64 x 135 x 6.5',10,bold=True,center=True);text(251,25,'MAX 86 x 175 x 14',10,bold=True,center=True)
for i,s in enumerate(['One universal body','phone front Z=15.00','rear shims 1.00–8.50','all fit checks nominal','leather/lining not modelled','window position set inside','no claim of call-only lock']):
 text(329,224-i*10,s,9,red if i>=4 else ink)
c.showPage()
# sheet 2 carrier positions
header(2,'Carrier / adjustable width and height','Bottom datum Y=8.00. Top bar translates 40.00; left/right jaw translation 11.00 each. Shoes require soft pads and position retention.')
front(91,46,64,135,0,'base');front(251,46,86,175,0,'base')
text(91,25,'SMALL CONFIGURATION',10,bold=True,center=True);text(251,25,'LARGE CONFIGURATION',10,bold=True,center=True)
for i,s in enumerate(['Rails X=50.50..54.50','and mirrored left','top guide slots X=±48.70','Y145.90..185.90 centers','bottom crossbar Y2..7.20','top bar Y=8+H+0.80','nominal 5.20 long','actual fixing details TBD']):
 text(329,224-i*9,s,9,red if i==7 else ink)
c.showPage()
# sheet 3 guard & tiles
header(3,'Rigid guard / call window inserts','A5 cover: clear/opaque rear-loaded captive tiles; one touch-access opening. Slot selection before closing. Hardware and leather trim not released.','1:1 / 2:1')
front(90,46,75,155,2,'panel')
text(90,25,'A5 FRONT GUARD',10,bold=True,center=True)
# tile enlarged 2:1 dimensions
cx,cy=279,173;k=2
rect(cx-45*k,cy-1*k,90*k,30*k,base);rect(cx-39.8*k,cy+.2*k,79.6*k,27.6*k,tile)
for x in [-43,43]:circ(cx+k*x,cy+14*k,1.1*k,white,red)
hd(cx-45*k,cx+45*k,cy+29*k,cy+35*k,'90.00 FLANGE')
hd(cx-39.8*k,cx+39.8*k,cy+.2*k,cy-9*k,'79.60 INSERT')
vd(cy-1*k,cy+29*k,cx+45*k,cx+50*k,'30.00')
vd(cy+.2*k,cy+27.8*k,cx-39.8*k,cx-51*k,'27.60')
text(cx,cy+14*k,'A6 tile 2:1 view',10,bold=True,center=True)
for i,s in enumerate(['Five openings, Y starts 14 / 49 / 84 / 119 / 154; each H28.00.','Guard thickness 2.50 (Z18.00..20.50).','Tile body Z18.00..20.50; rear flange Z17.00..18.00.','2x nominal hole 2.20 at X±43.00, Y centre. Retainer and concealment TBD.','Transparent NON-TOUCH blank optional; do not rely on plastic alone to block touch.','Actual call UI tested by OS, lock/unlock state, language and app.']):
 text(164,136-i*10,s,9,red if i>=3 else ink)
c.showPage()
# sheet 4 section at open and blank, 3:1
header(4,'Sections / adjustable thickness and screen clearance','F = 15.00 front plane. Z datum rear support top. Width example 75 mm, worst-case thickness 14.00 and 6.50. Scale 2.5:1.','2.5:1')
def section(cx,cy,t,k=2.5,closed=True):
 w=75;z=15-t
 R=lambda x,zz,ww,hh,f=None,st=ink:rect(cx+k*x,cy+k*zz,k*ww,k*hh,f,st)
 R(-54.5,-3,4,20.5,base);R(50.5,-3,4,20.5,base);R(-54.5,-3,109,3,base)
 R(-w/2+4,0,w-8,z,tile);R(-w/2,z,w,t,None,dim)
 if closed:
  R(-54.5,18,109,2.5,skin);R(-45,17,90,1,tile)
 else:
  R(-54.5,18,14.5,2.5,skin);R(40,18,14.5,2.5,skin)
 circle=circ
 circ(cx+AX*k,cy+AZ*k,3*k,base);circ(cx+AX*k,cy+AZ*k,1.4*k,white)
 vd(cy+k*z,cy+15*k,cx+w/2*k,cx+44*k,f'{t:.2f} PHONE')
 vd(cy,cy+k*z,cx-w/2*k,cx-44*k,f'{z:.2f} SHIM')
 vd(cy+15*k,cy+k*(17 if closed else 18),cx+w/2*k,cx+49*k,'2.00 GAP' if closed else '3.00')
 text(cx,cy+(z+t/2)*k,'PHONE',9,dim,center=True)
 text(cx,cy-12,'REAR STRAP / ADJUSTABLE SHIM',8,center=True)
section(198,166,14,2.5,True)
text(14,236,'A-A / THICK PHONE: Z rear 1.00; guard with closed tile',10,bold=True)
section(198,57,6.5,2.5,False)
text(14,127,'B-B / THIN PHONE: Z rear 8.50; open touch window',10,bold=True)
text(14,28,'No screen pressure. Soft pads, edge access, touch-blocking, side buttons and acoustics are live-device acceptance items.',8.5,red)
c.showPage()
# sheet 5 critical slide and hinge parts
header(5,'Common interface details / A2-A4 and hinge','Nominal assembly coordinates. All dimensions in mm. Engineering fits to be frozen after real machining/soft-pad trial.','2:1 / 4:1 / 1:1 / 5:1')
# width-adjustable crossbar 2:1
cx,cy=122,213;k=2
rect(cx-50.3*k,cy,k*100.6,5.2*k,base)
for s in [-1,1]:
 a,b=sorted([s*34.3,s*45.3]);rect(cx+a*k,cy+(2.6-1.2)*k,(b-a)*k,2.4*k,white,red)
 for x in [a,b]:circ(cx+x*k,cy+2.6*k,1.2*k,white,red)
 circ(cx+s*48.7*k,cy+2.1*k,1.25*k,white)
hd(cx-50.3*k,cx+50.3*k,cy+5.2*k,cy+13*k,'100.60')
text(15,203,'A2/A3 shared crossbar. Y2..7.20; Z0.20..3.20. Top bar translated by H+6.80.',9)
text(15,195,'Width-slot centres X±34.30..45.30, Y4.60, R1.20. Guide holes X±48.70, Y4.10, dia 2.50.',9)
text(15,187,'Top position Y=8+H+0.80; fixed length slot centres Y145.90..185.90, X±48.70.',9)
# jaw detail simplified local coordinates 4:1
cx,cy=50,97;k=4
rect(cx+.8*k,cy+3*k,3*k,17*k,tile)
rect(cx-3*k,cy+3*k,6.8*k,4.2*k,tile)
circ(cx+2.3*k,cy+4.6*k,1*k,white,red)
hd(cx-3*k,cx+3.8*k,cy+3*k,cy-1*k,'6.80')
vd(cy+3*k,cy+20*k,cx+3.8*k,cx+12*k,'17.00')
text(15,88,'A4 bottom jaw local X=phone side.',9);text(15,81,'Mirror left; upper jaw moves with top bar.',9)
text(15,74,'Lower jaw Y3..20, end lip Y3..7.20.',8.5)
text(15,67,'Upper jaw Y=phone top-12..+5.00.',8.5)
text(15,60,'End lip Y=phone top+0.80..+5.00.',8.5)
text(15,53,'Upper hole Y=phone top+3.40, dia 2.00.',8.5)
text(15,46,'Side clearance 0.80; pad material TBD.',8.5,red)
# hinge longitudinal 1:1
text(145,168,'HINGE Y COORDINATES (1:1)',11,bold=True)
ox,oy=151,150
for a,b,f,lab in [(5,20,base,'A1'),(22,37,skin,'A5'),(75,90,base,'A1'),(92,107,skin,'A5'),(150,165,base,'A1'),(167,182,skin,'A5')]:
 rect(ox+a,oy-3,b-a,6,f);text(ox+(a+b)/2,oy-1,lab,7,center=True)
 text(ox+a,oy+9,str(a),7,dim,center=True);text(ox+b,oy+4.5,str(b),7,dim,center=True)
hd(ox+4,ox+183,oy-3,oy-10,'179.00 PIN LENGTH')
text(195,124,'Section 5:1',8,center=True);circ(195,102,15,base);circ(195,102,7,white);circ(195,102,6.25,tile)
text(220,116,'Axis X=-58.50, Z=21.70',9,bold=True)
text(220,108,'Barrel OD 6.00; bore ID 2.80 +0.10/0.00*',9)
text(220,100,'Shaft OD 2.50; 179.00 long; Y4..183',9)
text(220,92,'End retention, stops, radii and assembly screws to DFM.',9,red)
text(145,60,'* Prototype nominal fit. Non-fit features target ±0.30; locating features ±0.15.',9)
text(145,50,'Critical locking and fatigue dimensions must be verified by mechanical engineer.',9,red)
c.showPage()
# sheet 6 module envelope
header(6,'Electrical / lock module interfaces and leather wrap','A7/A8 excluded from finished CAD; exact component BOM/PCB, keeper and emergency mechanical release require supplier development.','1.5:1 / 3:1')
text(15,236,'LOWER CONTROL BAY / RESERVED PACKAGING REGION (1.5:1)',11,bold=True)
cx,cy=124,202;k=1.5
rect(cx-54.5*k,cy-18*k,109*k,19*k,base)
rect(cx-44*k,cy-16*k,88*k,14*k,skin,red)
hd(cx-44*k,cx+44*k,cy-2*k,cy+7*k,'88.00 INTERNAL RESERVE')
vd(cy-16*k,cy-2*k,cx+44*k,cx+53*k,'14.00')
text(cx,cy-11*k,'Battery / PCB / connector / controls',9,center=True)
text(222,232,'Budget bay Z=0..16.00 (not a finished enclosure).',10)
text(222,222,'Cell holder & fire-resistant barrier; dimensions by cell supplier.',9)
text(222,212,'USB-C recharge socket on folio bottom, not phone connection.',9)
text(222,202,'Two modes; 5/10 min hardware input; silent display.',9)
text(222,192,'No external radio / app / data interface.',9,red)
line(14,153,406,153)
text(15,143,'SIDE LATCH INTERFACE / 3:1 (right side)',11,bold=True)
cx,cy=43,37;k=3
rect(cx+53.5*k-160,cy+78*k-234,9*k,34*k,base)
rect(cx+54*k-160,cy+86*k-234,6.5*k,18*k,skin)
rect(cx+56*k-160,cy+92*k-234,3.4*k,6.5*k,white,red)
for yy in [84,106]:circ(cx+58.5*k-160,cy+yy*k-234,1.3*k,white,red)
# actual used scale 3:1 
text(91,126,'Scale 3:1. Mount X53.50..62.50, Y78..112; Z-3.00..0.00.',10)
text(91,116,'2x dia 2.60 at X58.50, Y84 and Y106; keeper slot 3.40 x 6.50.',9)
text(91,106,'Guard ear X54.00..60.50, Y86..104; slot X56..59.40, Y92..98.50.',9)
text(91,96,'A8 latch module must be normally releasable without electrical power.',9,red)
text(91,86,'Hold mechanism, emergency release, spring and strain relief: not frozen.',9,red)
text(91,69,'LEATHER: 0.8–1.2 mm cosmetic wrap; rigid underlying case, open acoustic paths.',9)
text(91,59,'Target exterior finish and thickness set by sample. Do not cover sensor/speaker.',9)
text(91,47,'A1 base/A5 guard must not contact the live screen, use soft pads and safety radii.',9,red)
text(91,33,'NO TOOLING before actual device tests, locked-mode emergency release and electrical validation.',9,red)
c.showPage();c.save()
