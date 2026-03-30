import streamlit as st
import os
from ui_theme import apply_dark_medical_theme

apply_dark_medical_theme()

st.header("Upload EEG Signal")

uploaded = st.file_uploader(
    "Upload EEGLAB (.set) file",
    type=["set"]
)

os.makedirs("temp", exist_ok=True)

if uploaded is not None:
    save_path = os.path.join("temp", uploaded.name)

    with open(save_path, "wb") as f:
        f.write(uploaded.getbuffer())

    st.session_state.eeg_file_path = save_path
    st.session_state.eeg_filename = uploaded.name

    st.success(f"Uploaded: {uploaded.name}")

if "eeg_filename" in st.session_state:
    st.info(f"Current EEG file: {st.session_state.eeg_filename}")

st.markdown("""
<style>
/* Style the Browse files button */
button[kind="secondary"] {
    background: #0EA5E9 !important;
    color: #020617 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    padding: 0.55em 1.4em !important;
    box-shadow: 0 0 10px rgba(14,165,233,0.45) !important;
    border: none !important;
}

/* Hover effect */
button[kind="secondary"]:hover {
    background: #38BDF8 !important;
}
</style>
""", unsafe_allow_html=True)
