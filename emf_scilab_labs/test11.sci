clear;
clc;
close('all'); // Close all graphics windows

s = %s;
numerator = s + 40;
denominator = s * (s + 20) * (s^2 + 60*s + 1002);

G = syslin('c', numerator, denominator);
disp(G, 'The given transfer function G(s) =');

a = gca();
a.clip_state = 'on';

nyquist(G, -1000, 1000); // Nyquist plot range from -1000 to 1000
xgrid(color('gray'));

a.data_bounds = [-5 -5; 5 5]; // You can adjust this range as needed
a.box = 'on';
