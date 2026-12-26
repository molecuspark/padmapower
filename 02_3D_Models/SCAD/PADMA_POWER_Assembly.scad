
// PADMA-POWER conceptual assembly — editable OpenSCAD source
// Units: millimetres. All dimensions are provisional visualisation assumptions,
// NOT verified engineering dimensions or fabrication-ready drawings.
$fn=64;
rotor_height=1500;
rotor_radius=420;
blade_width=100;
platform_length=5000;
platform_width=3000;
pontoon_length=4600;
pontoon_width=450;
pontoon_height=550;

module helical_blade(){
  // Twisted extruded rectangular ribbon; visual concept only.
  linear_extrude(height=rotor_height, twist=360, slices=100)
    translate([rotor_radius-blade_width/2, -blade_width/2, 0])
      square([blade_width, blade_width], center=false);
}
module rotor(){
  color("silver") cylinder(h=rotor_height, r=35);
  color("lightsteelblue") helical_blade();
  for(z=[100,1400]) translate([0,0,z]) difference(){
    cylinder(h=35,r=430); translate([0,0,-1]) cylinder(h=37,r=390);
  }
}
module pontoon(x){
  color("royalblue") translate([x,0,-450])
    cube([pontoon_length,pontoon_width,pontoon_height],center=true);
}
module assembly(){
  pontoon(-1900); pontoon(1900);
  color("slategray") translate([0,0,-50]) cube([platform_length,platform_width,180],center=true);
  for(x=[-1550,0,1550]){
    translate([x,0,40]) rotor();
    color("dimgray") translate([x,0,1650]) cylinder(h=320,r=230);
  }
  for(x=[-1300,-430,430,1300])
    color("midnightblue") translate([x,950,500]) rotate([8,0,0]) cube([780,950,55],center=true);
}
assembly();
