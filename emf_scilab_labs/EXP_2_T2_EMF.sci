clc;
clear;

disp("DIELECTRIC – FREE SPACE BOUNDARY CONDITION IN ELECTRIC FIELD");
disp("------------------------------------------------------------");

theta_1 = input("Enter the value of theta1 (in degrees) = ");
theta_2 = input("Enter the value of theta2 (in degrees) = ");
er1 = input("Enter the value of relative permittivity er1 = ");

tan_ratio = tand(theta_1) / tand(theta_2);   // Boundary condition relation
er2 = er1 * tan_ratio;

disp("------------------------------------------------------------");
disp("THE VALUE OF RELATIVE PERMITTIVITY er2 IS = ");
disp(er2);
