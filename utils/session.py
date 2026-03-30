import uuid
import streamlit as st

def init_session():
    if "patient_id" not in st.session_state:
        st.session_state.patient_id = str(uuid.uuid4())[:8]

    if "eeg_file_path" not in st.session_state:
        st.session_state.eeg_file_path = None

    if "report" not in st.session_state:
        st.session_state.report = None
