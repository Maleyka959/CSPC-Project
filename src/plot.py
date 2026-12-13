import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import spectrogram
from dsp import load, flt

if __name__ == "__main__":
    h1, h_fs = load("data/H-H1_LOSC_4_V2-1126259446-32.hdf5")
    l1, l_fs = load("data/L-L1_LOSC_4_V2-1126259446-32.hdf5")
    if not (len(h1)==len(l1) and np.isclose(h_fs, l_fs)):
        raise ValueError

    w = int(round(0.02 * h_fs))
    h_signal, _ = flt(h1, h_fs, w)
    l_signal, _ = flt(l1, l_fs, w)

    df = pd.read_csv("results/tables/metrics.csv")
    dt = float(df["dt_ms"].iloc[0])
    lag = int(round((dt / 1000.0) * h_fs))
    l_shift = -np.roll(l_signal, lag)

    #waveforms around 16.4s:
    t = np.arange(len(h1)) / h_fs
    start = int(16.25 * h_fs)
    end = int(16.55 * h_fs)

    fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(9, 5))
    ax1.plot(t[start:end], h_signal[start:end], label="H1")
    ax1.set_ylabel("Strain")
    ax1.set_title("H1 and L1 Filtered Waveforms")
    ax1.legend()

    ax2.plot(t[start:end], l_signal[start:end], alpha=0.5, label="L1")
    ax2.plot(t[start:end], l_shift[start:end], "--", label=f"-L1 shifted ({dt:.2f} ms)")
    ax2.set_xlabel("Time (s)")
    ax2.set_ylabel("Strain")
    ax2.legend()

    plt.tight_layout()
    plt.savefig("results/figures/waveforms.png", dpi=150)
    plt.close()

    #spectrum and spectrogram:
    quiet = h1[:int(5 * h_fs)]
    burst = h1[int(15.9 * h_fs):int(16.9 * h_fs)]
    fq = np.fft.rfftfreq(len(quiet), 1 / h_fs)
    aq = np.abs(np.fft.rfft(quiet - np.mean(quiet))) / len(quiet) * 2
    fb = np.fft.rfftfreq(len(burst), 1 / h_fs)
    ab = np.abs(np.fft.rfft(burst - np.mean(burst))) / len(burst) * 2

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
    ax1.loglog(fq[1:], aq[1:], label="Quiet (0-5 s)")
    ax1.loglog(fb[1:], ab[1:], alpha=0.8, label="Merger (~16.4 s)")
    ax1.axvline(35, color="r", linestyle="--", label="35-350 Hz")
    ax1.axvline(350, color="r", linestyle="--")
    ax1.set_xlim(10, h_fs / 2)
    ax1.set_xlabel("Frequency (Hz)")
    ax1.set_ylabel("Amplitude")
    ax1.set_title("H1 Amplitude Spectrum")
    ax1.legend()

    sf, st, S = spectrogram(h_signal, fs=h_fs, nperseg=256, noverlap=240)
    t_mask = (st >= 15.8) & (st <= 16.8)
    f_mask = (sf >= 20) & (sf <= 400)
    ax2.pcolormesh(st[t_mask], sf[f_mask], 10 * np.log10(S[np.ix_(f_mask, t_mask)] + 1e-60), shading="auto")
    ax2.set_xlabel("Time (s)")
    ax2.set_ylabel("Frequency (Hz)")
    ax2.set_title("H1 Spectrogram")

    plt.tight_layout()
    plt.savefig("results/figures/spectrogram.png", dpi=150)
    plt.close()
