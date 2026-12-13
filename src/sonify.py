import numpy as np
from scipy.signal.windows import tukey
from scipy.io import wavfile
from dsp import load, flt

def make_wav(h_sig, l_sig, fs, out="results/chirp.wav"):
    s1 = int(15.4 * fs)
    s2 = int(17.4 * fs)
    win = tukey(s2 - s1, alpha = 0.1)
    h_clip = h_sig[s1:s2] * win
    l_clip = l_sig[s1:s2] * win

    wav = np.column_stack([h_clip, l_clip])
    peak = np.max(np.abs(wav))
    if peak == 0 or not np.all(np.isfinite(wav)):
        raise ValueError
    wav = (wav / peak) * 0.9

    wavfile.write(out, int(fs // 2), (wav * 32767).astype(np.int16))
    return wav

if __name__ == "__main__":
    h1, h_fs = load("data/H-H1_LOSC_4_V2-1126259446-32.hdf5")
    l1, l_fs = load("data/L-L1_LOSC_4_V2-1126259446-32.hdf5")
    if not (len(h1)==len(l1) and np.isclose(h_fs, l_fs)):
        raise ValueError

    w = int(round(0.02 * h_fs))
    h_signal, _ = flt(h1, h_fs, w)
    l_signal, _ = flt(l1, l_fs, w)
    make_wav(h_signal, l_signal, h_fs)