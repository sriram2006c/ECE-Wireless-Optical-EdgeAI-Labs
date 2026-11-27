clc;
clear;
close;

// Given values
Zo = 200;                   // Characteristic impedance (ohms)
ZR = 650 - (%i*475);        // Load impedance (ohms)

// Reflection coefficient
K = (ZR - Zo) / (ZR + Zo);

// Magnitude of reflection coefficient
ampK = abs(K);

// Standing Wave Ratio
S = (1 + ampK) / (1 - ampK);

// Display result (rounded to 3 decimal places)
printf("(c) Standing Wave Ratio (VSWR) = %.3f\n", S);
