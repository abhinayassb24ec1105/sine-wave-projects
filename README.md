 Mathematical Sine Wave Signal Generator

This is an Electronics and Signal Processing engineering project built on Windows 11. It mathematically models a continuous sine wave signal, plots its time-domain waveform, exports it as a digital audio file, and plays it back.



Technical Specifications
* **Signal Type:** Continuous Sine Wave
* **Frequency ($f$):** 440.0 Hz (Standard Musical Pitch A4)
* **Sampling Rate ($F_s$):** 44,100 Hz (CD Quality Audio Standard)
* **Duration:** 3.0 Seconds
* **Mathematical Function:** $x(t) = A \cdot \sin(2\pi f t)$



  Project Structure
* `src/generator.py` - Core Python script utilizing NumPy, SciPy, and Matplotlib.
* `assets/sine_waveform.png` - Time-domain visual plot showing the signal cycles.
* `assets/output_tone.wav` - Exported 16-bit audio file of the pure tone.



 Requirements & Execution
Built with Python 3.14+ on Windows 11 using a virtual environment (`venv`).
