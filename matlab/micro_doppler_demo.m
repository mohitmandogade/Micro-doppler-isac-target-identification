% Micro-Doppler signal-level demonstrator inspired by IJTSRD71562.
% This is a synthetic educational reimplementation, not original project code.

clear; close all; clc;

% Paper example values (as stated in the publication)
fv = 10;               % vibration frequency (Hz)
A = 1;                  % normalized amplitude
Dv_cm = 0.1;            % vibration displacement (cm)
lambda_cm = 3;          % wavelength (cm)
f0 = 40;                % reference frequency (Hz)
T = 1;                  % duration (s)
Fs = 2000;              % sample rate (Hz)

t = 0:1/Fs:T-1/Fs;
x_cm = Dv_cm .* sin(2*pi*fv.*t);

% Monostatic phase modulation: 4*pi*x/lambda
phase_deviation = 4*pi*x_cm./lambda_cm;
stationary_return = A .* cos(2*pi*f0.*t);
vibrating_return = A .* cos(2*pi*f0.*t + phase_deviation);

% Time-domain plot
figure('Name','Radar return');
plot(t(1:400), stationary_return(1:400), 'DisplayName','Stationary reflector');
hold on;
plot(t(1:400), vibrating_return(1:400), 'DisplayName','Vibrating reflector');
grid on; xlabel('Time (s)'); ylabel('Normalized amplitude');
title('Synthetic radar return (first 0.2 s)');
legend('Location','best');

% STFT spectrogram
figure('Name','Micro-Doppler STFT');
[s,f,ts] = spectrogram(vibrating_return, hann(512,'periodic'), 448, 2048, Fs);
imagesc(ts, f, 20*log10(abs(s)+1e-12));
axis xy; ylim([0 120]); colorbar;
xlabel('Time (s)'); ylabel('Frequency (Hz)');
title('STFT spectrogram of synthetic vibrating-target return');
