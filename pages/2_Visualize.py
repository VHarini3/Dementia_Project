import streamlit as st
import mne
import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import spectrogram
from utils.session import init_session
from ui_theme import apply_dark_medical_theme

init_session()
apply_dark_medical_theme()

st.header("EEG Visualization")

# STOP IF NO FILE
if not st.session_state.eeg_file_path:
    st.warning("Please upload EEG file first.")
    st.stop()

raw = mne.io.read_raw_eeglab(
    st.session_state.eeg_file_path,
    preload=True,
    verbose=False
)

tab1, tab2, tab3 = st.tabs(["Raw EEG", "Spectrogram", "Topography"])

with tab1:
    fig = raw.plot(duration=10, n_channels=10, show=False)
    st.pyplot(fig)

with tab2:
    ch = 0
    data = raw.get_data(picks=[ch])[0]
    freqs, times, Sxx = spectrogram(data, fs=raw.info["sfreq"])

    fig, ax = plt.subplots()
    ax.pcolormesh(times, freqs, 10 * np.log10(Sxx))
    ax.set_ylim(0, 50)
    ax.set_ylabel("Frequency (Hz)")
    ax.set_xlabel("Time (s)")
    st.pyplot(fig)

with tab3:
    raw.set_montage("standard_1020", match_case=False)
    evoked = mne.EvokedArray(
        np.mean(raw.get_data(), axis=1)[:, None],
        raw.info
    )
    st.pyplot(evoked.plot_topomap(times=0, show=False))
