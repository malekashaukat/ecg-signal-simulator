import numpy as np
import matplotlib.pyplot as plt

def generate_ecg(bpm=60, duration=5, sampling_rate=500):
    """
    Generates a simplified simulated ECG waveform.
    
    bpm: heart rate in beats per minute
    duration: length of signal in seconds
    sampling_rate: samples per second
    """
    t = np.linspace(0, duration, int(duration * sampling_rate))
    heart_rate_hz = bpm / 60
    
    # Simplified ECG using sum of Gaussian pulses to mimic P, QRS, T waves
    ecg_signal = np.zeros_like(t)
    beat_interval = 1 / heart_rate_hz
    
    for beat_time in np.arange(0, duration, beat_interval):
        # P wave
        ecg_signal += 0.1 * np.exp(-((t - beat_time - 0.1) ** 2) / (2 * 0.01 ** 2))
        # QRS complex (the big spike)
        ecg_signal += 1.0 * np.exp(-((t - beat_time - 0.2) ** 2) / (2 * 0.005 ** 2))
        # T wave
        ecg_signal += 0.2 * np.exp(-((t - beat_time - 0.35) ** 2) / (2 * 0.02 ** 2))
    
    return t, ecg_signal

def plot_ecg(bpm=60, duration=5, save=False, filename="ecg_output.png"):
    t, ecg = generate_ecg(bpm=bpm, duration=duration)
    plt.figure(figsize=(12, 4))
    plt.plot(t, ecg, color='crimson')
    plt.title(f"Simulated ECG Signal at {bpm} BPM")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude (mV)")
    plt.grid(True)
    
    if save:
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        print(f"ECG plot saved as {filename}")
    
    plt.show()
    if __name__ == "__main__":
    plot_ecg(bpm=75, duration=5, save=True, filename="ecg_output.png")
