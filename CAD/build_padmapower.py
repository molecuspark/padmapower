"""Build the PADMA-POWER concept CAD assembly (mm) with CadQuery 2.5+.
Outputs STEP and STL beside this script. Not a fabrication-certified design.
"""
import math, os
import cadquery as cq
from cadquery import exporters

OUT=os.path.dirname(os.path.abspath(__file__))
D,H,C=300.0,600.0,50.0
TOP=-250.0
BOTTOM=TOP-H
SPACING=600.0
SHAFT=20.0
PONTOON_D,PONTOON_L,PONTOON_CTC=400.0,3000.0,2000.0
assy=cq.Assembly(name="PADMA-POWER concept assembly")
idx=0

def add(shape,name,color):
    global idx
    idx+=1
    assy.add(shape,name=f"{idx:03d} {name}",color=color)

def box(x,y,z,lx,ly,lz):
    return cq.Workplane("XY").box(lx,ly,lz).translate((x,y,z)).val()

def cyl(r,h,p,axis=(0,0,1)):
    return cq.Solid.makeCylinder(r,h,cq.Vector(*p),cq.Vector(*axis))

def naca(chord=C,n=16):
    xs=[(1-math.cos(math.pi*i/n))/2 for i in range(n+1)]
    up=[]; lo=[]
    for x in xs:
        yt=5*.18*(.2969*math.sqrt(max(x,1e-10))-.126*x-.3516*x*x+.2843*x**3-.1015*x**4)
        up.append((x*chord,yt*chord)); lo.append((x*chord,-yt*chord))
    return up[::-1]+lo[1:]

def blade(cx,sign,phase):
    pts=naca(); wires=[]; rc=142.5
    for k in range(7):
        f=k/6; z=TOP-f*H
        a=math.radians(phase+sign*120*f); er=(math.cos(a),math.sin(a)); et=(-math.sin(a),math.cos(a))
        v=[]
        for x,y in pts:
            t=x-C/2; r=rc+y
            v.append(cq.Vector(cx+r*er[0]+t*et[0],r*er[1]+t*et[1],z))
        wires.append(cq.Wire.makePolygon(v+[v[0]]))
    return cq.Solid.makeLoft(wires,ruled=False)

steel=cq.Color(.68,.72,.76); dark=cq.Color(.16,.20,.25)
blue=cq.Color(.04,.28,.78); pontoon=cq.Color(.82,.87,.91)
pv=cq.Color(.04,.12,.30); orange=cq.Color(.92,.42,.08)
purple=cq.Color(.36,.22,.62); green=cq.Color(.10,.48,.34)

# Twin HDPE pontoons, long axis along river flow (+Y).
for i,x in enumerate([-1000,1000],1):
    add(cyl(200,3000,(x,-1500,-100),(0,1,0)),f"HDPE pontoon {i} Ø400x3000",pontoon)
    add(cyl(202,16,(x,-1508,-100),(0,1,0)),f"pontoon {i} bow cap",steel)
    add(cyl(202,16,(x,1492,-100),(0,1,0)),f"pontoon {i} stern cap",steel)

# Deck and frame.
add(box(0,0,235,2200,1900,70),"deck plate",steel)
for x in [-1030,1030]: add(box(x,0,285,70,1900,70),"longitudinal beam",dark)
for y in [-900,900]: add(box(0,y,285,2130,70,70),"cross beam",dark)
for y in [-650,0,650]: add(box(0,y,175,2050,55,90),"pontoon cross member",steel)

# Three rotors; outer pair and centre rotor counter-rotate as proposed in paper.
rotor_x=[-SPACING,0,SPACING]
for i,x in enumerate(rotor_x):
    sign=1 if i in (0,2) else -1
    add(cyl(SHAFT/2,1300,(x,0,BOTTOM-35)),"AISI316 Ø20 rotor shaft",steel)
    add(cyl(82,18,(x,0,TOP-8)),"upper rotor hub",dark)
    add(cyl(82,18,(x,0,BOTTOM-10)),"lower rotor hub",dark)
    for b in range(3): add(blade(x,sign,b*120),f"rotor {i+1} NACA0018 blade {b+1}",blue)
    add(cyl(45,35,(x,0,TOP-20)),"upper bearing housing",dark)
    add(cyl(45,35,(x,0,BOTTOM-18)),"lower bearing housing",dark)
    add(box(x,0,360,190,170,100),"3:1 gearbox envelope",dark)
    add(cyl(62,170,(x,0,410)),"PMSG envelope",steel)
    add(cyl(35,22,(x,0,580)),"generator end cap",dark)
    add(cyl(30,65,(x,0,280)),"shaft coupling",orange)

# Continuous lower bearing bracket and saddles.
add(box(0,0,BOTTOM-38,2*SPACING+220,80,36),"lower bearing support bracket",dark)
for x in rotor_x: add(box(x,0,BOTTOM-38,150,120,55),"lower bearing saddle",steel)

# Elevated PV frame: 1.6 m2 / approx. 320 Wp.
for x in [-780,780]:
    for y in [-470,470]: add(cyl(24,700,(x,y,270)),"PV canopy post",steel)
add(box(0,0,985,1700,1100,35),"PV backing frame",dark)
add(box(0,0,1008,1600,1000,8),"PV array 1.6m2 320Wp",pv)

# Electrical enclosure, battery, BMS, ESP32 and 24V bus (packaging envelopes).
add(box(650,570,430,620,500,360),"IP enclosure shell",purple)
add(box(650,570,615,620,500,20),"enclosure lid",dark)
add(box(650,570,420,440,330,230),"8S LiFePO4 25.6V 120Ah battery envelope",green)
add(box(650,570,555,170,100,18),"BMS board",orange)
add(box(830,570,555,75,55,15),"ESP32 board",blue)
add(box(520,570,555,90,55,15),"fuse and disconnect",dark)
add(box(650,420,555,160,55,15),"24V DC bus board",steel)
for x in rotor_x: add(box(x,-430,360,135,110,70),"three-phase rectifier",orange)
add(box(-700,-600,360,260,150,100),"hydro charge controller 20A",dark)
add(box(-400,-600,360,260,150,100),"PV MPPT controller 20A",dark)
add(box(-100,-600,360,250,130,100),"dump load >=400W",orange)
add(box(250,-600,360,230,130,100),"DC disconnect and fuses",dark)
add(box(650,-600,360,250,130,100),"optional 500W inverter",steel)

# Upstream debris deflector and schematic mooring bridles.
add(cq.Solid.makeCylinder(22,1900,cq.Vector(-950,-1460,60),cq.Vector(1,0,0)),"debris deflector",orange)
for x in [-1000,1000]:
    for y in [-1400,1400]:
        a=cq.Vector(x,y,100); b=cq.Vector(x*1.35,y*1.18,-250); v=b-a
        add(cq.Solid.makeCylinder(8,v.Length,a,v.normalized()),"mooring bridle line",dark)

step=os.path.join(OUT,"PADMA_POWER_Assembly.step")
stl=os.path.join(OUT,"PADMA_POWER_Assembly.stl")
assy.save(step,exportType="STEP")
solids=[o.obj for o in assy.objects.values() if getattr(o,"obj",None) is not None]
exporters.export(cq.Compound.makeCompound(solids),stl,exportType="STL",tolerance=.25,angularTolerance=.12)
print(f"Created {step} and {stl}; {len(solids)} solids; 9 separate helical blades.")
