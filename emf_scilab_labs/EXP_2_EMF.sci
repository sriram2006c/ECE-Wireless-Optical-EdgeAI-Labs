clc;
clear;

// Given values
q = 5 * 10^-6;          // 5 micro coulomb
r = 0.04;               // 4 cm = 0.04 m

epsilon = 8.854e-12;    // permittivity of free space
pi = %pi;

// Electric field: E = q / (4*pi*epsilon*r^2)
E = q / (4 * pi * epsilon * r^2);
disp("Electric Field (E) =", E);

// Electric flux density: D = epsilon * E
D = epsilon * E;
disp("Electric Flux Density (D) =", D);

// Plotting
x = linspace(0, 10, 50);
y = E * exp(-0.1 * x);
z = D * exp(-0.1 * x);

figure();

// Electric Field plot
subplot(2, 2, 1);
plot2d(x, y);
xlabel("Distance (m)");
ylabel("Electric Field E (V/m)");
title("Electric Field Intensity");

// Electric Flux Density plot
subplot(2, 2, 2);
plot2d(x, z);
xlabel("Distance (m)");
ylabel("Electric Flux Density D (C/m^2)");
title("Electric Flux Density");
