clc;
clear;
close;

// Sampling parameters
Fs = 8000;              // Sampling frequency
t = 0:1/Fs:0.05;        // Time vector

// Input signal (Bass + Mid + Treble components)
x = sin(2*%pi*100*t) + sin(2*%pi*1000*t) + sin(2*%pi*5000*t);

// ---------------- FFT ----------------
N = length(x);
X = fft(x);

// Frequency vector
f = (0:N-1)*(Fs/N);

// ---------------- FILTER MASKS ----------------

// Bass: 0 – 250 Hz
bass_mask = (f <= 250);

// Mid: 250 – 4000 Hz
mid_mask = (f > 250) & (f <= 4000);

// Treble: > 4000 Hz
treble_mask = (f > 4000);

// ---------------- APPLY FILTERS ----------------

Bass_fft = X .* bass_mask;
Mid_fft = X .* mid_mask;
Treble_fft = X .* treble_mask;

// Convert back to time domain
bass = real(ifft(Bass_fft));
mid = real(ifft(Mid_fft));
treble = real(ifft(Treble_fft));

// Final equalized signal
output = bass + mid + treble;

// ---------------- PLOTS ----------------

// Input signal
figure(1)
plot(t,x)
title("Input Audio Signal")
xlabel("Time")
ylabel("Amplitude")

// Bass
figure(2)
plot(t,bass)
title("Bass Output (Low Frequency)")
xlabel("Time")
ylabel("Amplitude")

// Mid
figure(3)
plot(t,mid)
title("Midrange Output")
xlabel("Time")
ylabel("Amplitude")

// Treble
figure(4)
plot(t,treble)
title("Treble Output")
xlabel("Time")
ylabel("Amplitude")

// Final Output
figure(5)
plot(t,output)
title("Final Equalized Output")
xlabel("Time")
ylabel("Amplitude")

// Frequency Spectrum
figure(6)
plot(f,abs(X))
title("Frequency Spectrum of Input Signal")
xlabel("Frequency (Hz)")
ylabel("Magnitude")
