// PADMA-POWER — parametric concept assembly, revision 1
// Derived from PADMA-POWER_IEEE_Paper_NANOTICS_revised.pdf
// Units: mm; waterline Z=0; river flow +Y. Concept only, not fabrication-ready.
$fn=48;
rotor_count=3; blades_per_rotor=3;
rotor_diameter=300; rotor_height=600; blade_chord=50;
blade_profile="NACA 0018"; blade_wrap_deg=120;
shaft_diameter=20; rotor_spacing=600;
rotor_top_z=-250; rotor_bottom_z=rotor_top_z-rotor_height;
blade_center_radius=142.5;
pontoon_diameter=400; pontoon_length=3000; pontoon_spacing=2000;
deck_length=2200; deck_width=1900; deck_thickness=70;
pv_area=1.6; pv_rating_wp=320; pv_length=1600; pv_width=1000;
battery_nominal_v=25.6; battery_capacity_ah=120; battery_energy_kwh=3.072;
dc_bus_v=24; gear_ratio=3;

// Symmetric NACA 0018 section; thickness ratio 18%, chord 50 mm.
function naca_t(x)=5*0.18*(0.2969*sqrt(x)-0.1260*x-0.3516*x*x+0.2843*x*x*x-0.1015*x*x*x*x);
function naca_profile(n=24)=concat(
  [for(i=[n:-1:0]) [i/n*blade_chord,naca_t(i/n)*blade_chord]],
  [for(i=[1:n]) [i/n*blade_chord,-naca_t(i/n)*blade_chord]]
);
module cylinder_y(d,h){ rotate([-90,0,0]) cylinder(d=d,h=h); }

module helical_blade(cx,phase=0,twist_sign=1){
  // Three separate blades per rotor; each blade wraps 120 degrees.
  translate([cx,0,rotor_bottom_z]) rotate([0,0,phase])
    linear_extrude(height=rotor_height,twist=-twist_sign*blade_wrap_deg,slices=36,convexity=10)
      translate([-blade_chord/2,blade_center_radius]) polygon(points=naca_profile());
}
module rotor(cx=0,twist_sign=1){
  color("silver") translate([cx,0,rotor_bottom_z-35]) cylinder(d=shaft_diameter,h=rotor_height+700);
  color("dimgray"){
    translate([cx,0,rotor_top_z-8]) cylinder(d=164,h=18);
    translate([cx,0,rotor_bottom_z-10]) cylinder(d=164,h=18);
    translate([cx,0,rotor_top_z-20]) cylinder(d=90,h=35);
    translate([cx,0,rotor_bottom_z-18]) cylinder(d=90,h=35);
  }
  for(b=[0:2]) color("royalblue") helical_blade(cx,b*120,twist_sign);
}
module pontoons(){
  for(x=[-pontoon_spacing/2,pontoon_spacing/2])
    color("gainsboro") translate([x,-pontoon_length/2,-100]) cylinder_y(pontoon_diameter,pontoon_length);
}
module deck(){
  color("silver") translate([0,0,235]) cube([deck_length,deck_width,deck_thickness],center=true);
  color("dimgray"){
    for(x=[-1030,1030]) translate([x,0,285]) cube([70,1900,70],center=true);
    for(y=[-900,900]) translate([0,y,285]) cube([2130,70,70],center=true);
  }
  color("silver") for(y=[-650,0,650]) translate([0,y,175]) cube([2050,55,90],center=true);
}
module generators(){
  for(x=[-rotor_spacing,0,rotor_spacing]){
    color("dimgray") translate([x,0,360]) cube([190,170,100],center=true); // 3:1 gearbox envelope
    color("silver") translate([x,0,410]) cylinder(d=124,h=170); // PMSG envelope
    color("darkslategray") translate([x,0,580]) cylinder(d=70,h=22);
    color("darkorange") translate([x,0,280]) cylinder(d=60,h=65);
  }
}
module lower_bracket(){
  color("dimgray") translate([0,0,rotor_bottom_z-38]) cube([2*rotor_spacing+220,80,36],center=true);
  color("silver") for(x=[-rotor_spacing,0,rotor_spacing])
    translate([x,0,rotor_bottom_z-38]) cube([150,120,55],center=true);
}
module pv_canopy(){
  color("silver") for(x=[-780,780],y=[-470,470]) translate([x,y,270]) cylinder(d=48,h=700);
  color("dimgray") translate([0,0,985]) cube([1700,1100,35],center=true);
  color("midnightblue") translate([0,0,1008]) cube([pv_length,pv_width,8],center=true);
}
module electrical_system(){
  // Enclosure/internal board dimensions are placeholder packaging envelopes.
  color("slateblue") translate([650,570,430]) cube([620,500,360],center=true);
  color("dimgray") translate([650,570,615]) cube([620,500,20],center=true);
  color("seagreen") translate([650,570,420]) cube([440,330,230],center=true); // 8S LiFePO4
  color("darkorange") translate([650,570,555]) cube([170,100,18],center=true); // BMS
  color("royalblue") translate([830,570,555]) cube([75,55,15],center=true); // ESP32
  color("dimgray") translate([520,570,555]) cube([90,55,15],center=true); // fuse/disconnect
  color("silver") translate([650,420,555]) cube([160,55,15],center=true); // 24V bus
  for(x=[-rotor_spacing,0,rotor_spacing])
    color("darkorange") translate([x,-430,360]) cube([135,110,70],center=true); // rectifiers
  color("dimgray"){
    translate([-700,-600,360]) cube([260,150,100],center=true); // hydro controller
    translate([-400,-600,360]) cube([260,150,100],center=true); // PV MPPT
    translate([250,-600,360]) cube([230,130,100],center=true); // LVD/fuses
  }
  color("darkorange") translate([-100,-600,360]) cube([250,130,100],center=true); // >=400W dump load
  color("silver") translate([650,-600,360]) cube([250,130,100],center=true); // optional inverter
}
module debris_mooring(){
  color("darkorange") translate([-950,-1460,60]) rotate([0,90,0]) cylinder(d=44,h=1900);
  color("dimgray") for(x=[-1000,1000],y=[-1400,1400])
    hull(){ translate([x,y,100]) sphere(d=16); translate([x*1.35,y*1.18,-250]) sphere(d=16); }
}
module padma_power(){
  pontoons(); deck();
  // Outer rotors CW, centre rotor CCW: proposed layout from the paper.
  rotor(-rotor_spacing,1); rotor(0,-1); rotor(rotor_spacing,1);
  lower_bracket(); generators(); pv_canopy(); electrical_system(); debris_mooring();
}
padma_power();
