import mne
import numpy as np
import joblib
from scipy import signal
from scipy.stats import entropy
import os

# -----------------------------
# Load trained segment model
# -----------------------------
MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "segment_model.pkl"
)

model = joblib.load(MODEL_PATH)


# -----------------------------
# Feature extraction (same as training)
# -----------------------------
def extract_features(segment, sfreq=500.0):
    features = []

    bands = {
        "delta": (0.5, 4),
        "theta": (4, 8),
        "alpha": (8, 13),
        "beta":  (13, 30)
    }

    for ch in segment:
        freqs, psd = signal.welch(ch, fs=sfreq, nperseg=sfreq * 2)

        band_powers = {}
        for band, (low, high) in bands.items():
            idx = np.logical_and(freqs >= low, freqs <= high)
            band_powers[band] = np.mean(psd[idx]) if np.any(idx) else 0

        # Absolute powers
        features.extend([
            band_powers["delta"],
            band_powers["theta"],
            band_powers["alpha"],
            band_powers["beta"]
        ])

        # Ratios
        features.append(band_powers["theta"] / (band_powers["alpha"] + 1e-6))
        features.append(band_powers["delta"] / (band_powers["alpha"] + 1e-6))

        # Spectral entropy
        psd_norm = psd / np.sum(psd)
        features.append(entropy(psd_norm))

        # Hjorth parameters
        activity = np.var(ch)
        diff1 = np.diff(ch)
        diff2 = np.diff(diff1)

        mobility = np.sqrt(np.var(diff1) / (activity + 1e-6))
        complexity = (
            np.sqrt(np.var(diff2) / (np.var(diff1) + 1e-6)) /
            (mobility + 1e-6)
        )

        features.extend([activity, mobility, complexity])

    return np.array(features)


# -----------------------------
# FINAL prediction function (UI-safe)
# -----------------------------
def predict_eeg_dementia(eeg_file_path, age=65, sex="M"):
    """
    Returns:
        label (str): Healthy / Dementia
        confidence (float): percentage
    """

    raw = mne.io.read_raw_eeglab(eeg_file_path, preload=True, verbose=False)

    # Preprocess
    raw.filter(0.5, 45, verbose=False)
    raw.notch_filter(50, verbose=False)

    data = raw.get_data()
    sfreq = raw.info["sfreq"]

    seg_len = int(10 * sfreq)
    n_segments = data.shape[1] // seg_len

    sex_val = 1 if sex == "M" else 0
    probs = []

    for i in range(n_segments):
        seg = data[:, i*seg_len:(i+1)*seg_len]
        feats = extract_features(seg, sfreq)
        feats = np.concatenate([feats, [age, sex_val]])

        p = model.predict_proba(feats.reshape(1, -1))[0][1]
        probs.append(p)

    avg_prob = float(np.mean(probs))
    confidence = round(avg_prob * 100, 2)
    label = "Dementia" if confidence >= 65 else "Healthy"

    return label, confidence
