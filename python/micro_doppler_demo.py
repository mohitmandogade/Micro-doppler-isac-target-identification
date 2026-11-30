"""
Micro-Doppler signal-level demonstrator inspired by IJTSRD71562.
This is a synthetic educational reimplementation, not the original project code.
"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import spectrogram

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)

# Paper example values (units and interpretation retained as stated in paper)
vibration_frequency_hz = 10.0
normalized_amplitude = 1.0
displacement_cm = 0.1
wavelength_cm = 3.0
reference_frequency_hz = 40.0
duration_s = 1.0
sample_rate_hz = 2000.0

t = np.arange(0.0, duration_s, 1.0 / sample_rate_hz)

# A stationary tone and a phase-modulated return for a vibrating reflector.
# For a monostatic radar, phase modulation is commonly expressed as
# 4*pi*x(t)/lambda. Here x and lambda are converted to the same units.
x_cm = displacement_cm * np.sin(2.0 * np.pi * vibration_frequency_hz * t)
phase_deviation = 4.0 * np.pi * x_cm / wavelength_cm
stationary_return = normalized_amplitude * np.cos(
    2.0 * np.pi * reference_frequency_hz * t
)
vibrating_return = normalized_amplitude * np.cos(
    2.0 * np.pi * reference_frequency_hz * t + phase_deviation
)

# Plot time-domain signals
fig, ax = plt.subplots(figsize=(10, 4.8))
ax.plot(t[:400], stationary_return[:400], label="Stationary reflector")
ax.plot(t[:400], vibrating_return[:400], label="Vibrating reflector", alpha=0.8)
ax.set_title("Synthetic radar return (first 0.2 s)")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Normalized amplitude")
ax.grid(True, alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(OUT / "time_domain_return.png", dpi=160)
plt.close(fig)

# STFT of vibrating return
f, ts, Sxx = spectrogram(
    vibrating_return,
    fs=sample_rate_hz,
    window="hann",
    nperseg=512,
    noverlap=448,
    nfft=2048,
    mode="magnitude",
)
keep = (f >= 0) & (f <= 120)
fig, ax = plt.subplots(figsize=(10, 5.2))
mesh = ax.pcolormesh(
    ts, f[keep], 20 * np.log10(Sxx[keep, :] + 1e-12),
    shading="auto", cmap="viridis"
)
ax.set_title("STFT spectrogram of synthetic vibrating-target return")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Frequency (Hz)")
fig.colorbar(mesh, ax=ax, label="Magnitude (dB, relative)")
fig.tight_layout()
fig.savefig(OUT / "micro_doppler_stft.png", dpi=160)
plt.close(fig)

print("Generated outputs:")
print(f"  {OUT / 'time_domain_return.png'}")
print(f"  {OUT / 'micro_doppler_stft.png'}")
print("Synthetic demonstration only; no classifier or hardware results.")
