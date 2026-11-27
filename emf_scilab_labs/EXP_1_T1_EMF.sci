clc;
clear;

// Given cylindrical coordinates
r = 5.62;
phi = 35;    // angle in degrees
z = 17;

// --------------------------
// Cylindrical to Cartesian
// --------------------------

x = r * cosd(phi);
y = r * sind(phi);

disp("Cylindrical to Cartesian p(x, y, z) = ");
disp([x, y, z]);

// --------------------------
// Cylindrical to Spherical
// --------------------------

r_sph = sqrt(r^2 + z^2);      // spherical radius
theta = acos(z / r_sph) * 180/%pi; // polar angle in degrees
phi_sph = phi;                // azimuth is same

disp("Cylindrical to Spherical s(r, theta, phi) = ");
disp([r_sph, theta, phi_sph]);
