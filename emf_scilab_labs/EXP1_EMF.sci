clc;
clear;

// Given Cartesian coordinates
x = 15;
y = 17;
z = 22.5;

// --------------------------
// Cartesian to Cylindrical
// --------------------------

r_cyl = sqrt(x^2 + y^2);
phi_cyl = atan(y, x) * 180/%pi;   // angle in degrees

disp("Cylindrical coordinates p(r, phi, z) = ");
disp([r_cyl, phi_cyl, z]);

// --------------------------
// Cartesian to Spherical
// --------------------------

r_sph = sqrt(x^2 + y^2 + z^2);
theta_sph = acos(z / r_sph) * 180/%pi;
phi_sph = phi_cyl;

disp("Spherical coordinates s(r, theta, phi) = ");
disp([r_sph, theta_sph, phi_sph]);
