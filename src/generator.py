import os
import numpy as np
import sounddevice as sd
from scipy.io import wavfile
import matplotlib.pyplot as plt

# 1. Configuration
FS = 44100       # Sampling rate (Hz)
DURATION = 3.0   # Length in seconds
FREQ = 440.0     # Frequency of Note A (Hz)
AMPLITUDE = 0.5  # Volume scale

# 2. Mathematical Sine Wave Generation
t = np.linspace(0, DURATION, int(FS * DURATION), endpoint=False)
sine_wave = AMPLITUDE * np.sin(2 * np.pi * FREQ * t)

# 3. Save a Visual Graph of the Wave
plt.figure(figsize=(10, 4))
plt.plot(t[:500], sine_wave[:500], color='blue')
plt.title(f"Sine Wave Signal ({FREQ} Hz)")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.savefig('assets/sine_waveform.png')

# 4. Export to a standard WAV audio file
wavfile.write('assets/output_tone.wav', FS, sine_wave.astype(np.float32))

# 5. Play the tone through your laptop speakers
print("🔊 Playing 440Hz sine wave tone...")
sd.play(sine_wave, FS)
sd.wait()
print("⏹️ Playback complete! Files created in 'assets/' folder.")