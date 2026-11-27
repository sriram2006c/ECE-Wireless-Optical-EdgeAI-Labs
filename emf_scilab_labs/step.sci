n = -10:10;
// Range of time indices
x = sign(n >= 0);
// Unit step signal
stem(n, x)
xlabel('n')
ylabel('Amplitude')
title('Unit Step Signal')
grid on
