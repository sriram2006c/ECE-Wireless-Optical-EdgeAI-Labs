clear; 
clc;  
R = 10;
L = 0.003;
f = 2*10^3;
G = 4*(10^-6);
C = 16*(10^-6);  
w = 2*%pi*f;  
// Series impedance
Z = R + (%i*w*L);  
// Shunt admittance
Y = G + (%i*w*C);  
// Characteristic impedance
Zo = sqrt(Z/Y);  
Zo_real = round(real(Zo)*10000)/10000;
Zo_imag = round(imag(Zo)*10000)/10000;
printf("Zo = %.4f + j(%.4f) ohms\n", Zo_real, Zo_imag); 
// Propagation constant
P = sqrt(Z*Y);  
alpha = real(P);
alpha1 = round(alpha*10000)/10000;
printf("Attenuation constant (alpha) = %.4f neper/km\n", alpha1); 
beta = imag(P);
beta1 = round(beta*10000)/10000;
printf("Phase constant (beta) = %.4f radians/km\n", beta1);
