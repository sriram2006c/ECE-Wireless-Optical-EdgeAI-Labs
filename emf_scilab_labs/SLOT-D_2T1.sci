clc;
clear;
close;

// Given values
Zo = 200;                  // Characteristic impedance
ZR = 650 - (%i*475);       // Load impedance

// Reflection coefficient
K = (ZR - Zo) / (ZR + Zo);

// Magnitude of reflection coefficient
ampK = abs(K);

// VSWR
S = (1 + ampK) / (1 - ampK);

// Display result
printf("Standing Wave Ratio (VSWR) = %.3f\n", S);
