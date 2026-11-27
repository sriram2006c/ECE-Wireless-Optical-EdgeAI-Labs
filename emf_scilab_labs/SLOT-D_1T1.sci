clc;
clear;
close;

// Given parameters (as per question)
R = 10;                   // ohm/km
L = 3.5e-3;               // H/km
C = 8e-6;                 // F/km
G = 4e-6;                 // S/km
f = 2e3;                  // 2 kHz

// Angular frequency
w = 2 * %pi * f;

// Series impedance
Z = R + %i*w*L;

// Shunt admittance
Y = G + %i*w*C;

// Characteristic impedance
Zo = sqrt(Z/Y);

printf("Characteristic Impedance Zo = %.4f + j(%.4f) ohms\n", real(Zo), imag(Zo));

// Propagation constant
gamma = sqrt(Z*Y);

alpha = real(gamma);
beta  = imag(gamma);

printf("Attenuation constant (alpha) = %.4f neper/km\n", alpha);
printf("Phase constant (beta) = %.4f rad/km\n", beta);
