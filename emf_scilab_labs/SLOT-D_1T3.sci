clear; 
clc;  
R = 10;
L = 0.003;
f = 2*10^3;
G = 4*(10^-6);
C = 16*(10^-6);  

w = 2*%pi*f;  

Z = R + (%i*w*L);  
Y = G + (%i*w*C);  

Zo = sqrt(Z/Y);  

Zo_real = round(real(Zo));  
Zo_imag = round(imag(Zo));  

printf("-Zo = %f + j(%f) ohms\n", Zo_real, Zo_imag); 

P = sqrt(Z*Y);  

a = real(P);  
a1 = round(a*10000)/10000;  
printf("-Attenuation constant a = %f neper/km\n", a1); 

b = imag(P);  
b1 = round(b*10000)/10000;  
printf("-Phase constant b = %f radians/km\n", b1);
