clc;
clear;

// Given spherical coordinates
r = 15;
phi = 15;      // in degrees
theta = 25;    // in degrees

// -----------------------------------------
// Spherical → Cartesian
// -----------------------------------------
x = r * sind(theta) * cosd(phi);
y = r * sind(theta) * sind(phi);
z = r * cosd(theta);

disp("Spherical to Cartesian p(x, y, z) = ");
disp([x, y, z]);

// -----------------------------------------
// Spherical → Cylindrical
// -----------------------------------------
p = r * sind(theta);   // cylindrical r
phi_cyl = phi;         // same azimuth
z_cyl = z;             // same z

disp("Spherical to Cylindrical (p, phi, z) = ");
disp([p, phi_cyl, z_cyl]);

