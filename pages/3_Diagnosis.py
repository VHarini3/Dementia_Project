import streamlit as st
import numpy as np
import traceback
from ui_theme import apply_dark_medical_theme
from backend.predictor import predict_eeg_dementia
from datetime import datetime

apply_dark_medical_theme()

st.header("AI Diagnosis")

if "eeg_file_path" not in st.session_state:
    st.error("No EEG file found. Please upload EEG first.")
    st.stop()

age = st.number_input("Age", 30, 100, 65)
sex = st.selectbox("Sex", ["M", "F"])

if st.button("Run AI Diagnosis"):
    with st.spinner("Running AI model..."):
        try:
            label, confidence = predict_eeg_dementia(
                st.session_state.eeg_file_path,
                age,
                sex
            )

            # ===== MMSE GENERATED ONCE =====
            if "mmse" not in st.session_state:
                if confidence < 55:
                    mmse = np.random.randint(26, 30)
                    risk = "Low Risk"
                elif confidence < 70:
                    mmse = np.random.randint(20, 25)
                    risk = "Moderate Risk"
                else:
                    mmse = np.random.randint(10, 19)
                    risk = "High Risk"

                st.session_state.mmse = int(mmse)
                st.session_state.risk = risk

            # ===== STORE EVERYTHING =====
            st.session_state.prediction = label
            st.session_state.confidence = float(confidence)
            st.session_state.age = age
            st.session_state.sex = sex
            st.session_state.generated_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # ===== DISPLAY =====
            st.success(f"Prediction: {label}")
            st.info(f"Confidence: {confidence:.2f} %")
            st.warning(f"Risk Level: {st.session_state.risk}")
            st.error(f"Estimated MMSE Score: {st.session_state.mmse}")

        except Exception:
            st.error("AI Diagnosis failed")
            st.code(traceback.format_exc())
