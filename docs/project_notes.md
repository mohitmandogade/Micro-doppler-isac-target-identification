# Project notes

## What is represented

The paper's fixed-target example describes a return with and without vibration and shows spectrograms. The demonstrator generates a sinusoidal reference return and applies sinusoidal phase modulation to represent vibration, then visualizes it using STFT.

## What is not represented

- No physical radar front-end or antenna
- No real measured dataset
- No ISAC communication subsystem or shared-resource scheduler
- No SVM/CNN training or target-classification benchmark
- No replication or verification of reported accuracy, latency, SNR, range, or power figures

## Portfolio demonstration checklist

- [ ] Run the Python script and confirm both figures are generated
- [ ] Run the MATLAB script and compare the plots
- [ ] Explain why target vibration creates time-varying Doppler sidebands
- [ ] Explain STFT window length, overlap, and frequency resolution
- [ ] Add a public dataset only after checking its license and documenting its source
