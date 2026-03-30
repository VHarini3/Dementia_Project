import streamlit as st
from datetime import datetime
import io
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer,
    ListFlowable, ListItem
)
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

# -------------------------------------------------
# FORCE SIDEBAR DARK THEME (REPORT PAGE)
# -------------------------------------------------
st.markdown("""
<style>
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #020617, #020617);
}
section[data-testid="stSidebar"] * {
    color: #E5E7EB;
}
section[data-testid="stSidebar"] a[aria-selected="true"] {
    background-color: #0EA5E9 !important;
    color: #020617 !important;
    border-radius: 8px;
}
section[data-testid="stSidebar"] a:hover {
    background-color: rgba(14,165,233,0.25);
    border-radius: 8px;
}

/* Download button = Run AI Diagnosis style */
div[data-testid="stDownloadButton"] > button {
    background: #0EA5E9 !important;
    color: #020617 !important;
    border-radius: 10px;
    font-weight: 600;
    padding: 0.55em 1.4em;
    box-shadow: 0 0 10px rgba(14,165,233,0.45);
    border: none;
}
</style>
""", unsafe_allow_html=True)

st.title("AI Clinical Report")

# -------------------------------------------------
# HARD CHECK
# -------------------------------------------------
required = ["prediction", "confidence", "risk", "mmse", "patient_id", "age", "sex"]
if not all(k in st.session_state for k in required):
    st.warning("Run AI Diagnosis first to generate report.")
    st.stop()

# -------------------------------------------------
# DATA
# -------------------------------------------------
prediction = st.session_state.prediction
confidence = st.session_state.confidence
risk = st.session_state.risk
mmse = st.session_state.mmse
patient_id = st.session_state.patient_id
age = st.session_state.age
sex = st.session_state.sex
generated_on = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# -------------------------------------------------
# CLINICAL INTERPRETATION
# -------------------------------------------------
if prediction == "Dementia":
    interpretation_points = [
        "EEG patterns suggest possible cognitive impairment.",
        "Consult a qualified neurologist.",
        "Undergo clinical cognitive assessment (MMSE / MoCA).",
        "Further neuroimaging may be advised."
    ]
else:
    interpretation_points = [
        "No significant EEG abnormalities detected.",
        "Routine cognitive monitoring is recommended.",
        "Maintain healthy cognitive habits.",
        "Repeat screening if symptoms develop."
    ]

# -------------------------------------------------
# STREAMLIT UI
# -------------------------------------------------
st.subheader("Neuro Dementia AI – Screening Report")

st.success(f"Prediction: {prediction}")
st.info(f"Confidence: {confidence:.2f}%")
st.warning(f"Risk Level: {risk}")
st.error(f"Estimated MMSE Score: {mmse}")

st.caption(f"Patient ID: {patient_id}")
st.caption(f"Age: {age} | Sex: {sex}")
st.caption(f"Generated on: {generated_on}")

st.markdown("---")

st.markdown("### 🧠 Clinical Interpretation")
for p in interpretation_points:
    st.write(f"• {p}")

st.caption("⚠️ AI-assisted, not a final diagnosis")
st.markdown("---")

# -------------------------------------------------
# PDF GENERATION
# -------------------------------------------------
def generate_pdf():
    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    elements = []

    # -------- TITLE --------
    elements.append(Paragraph(
        "<b>Neuro Dementia AI – Screening Report</b>",
        styles["Title"]
    ))
    elements.append(Spacer(1, 8))

    elements.append(Paragraph(
        "<i>AI-assisted, not a final diagnosis</i>",
        ParagraphStyle("center", alignment=1)
    ))
    elements.append(Spacer(1, 20))

    # -------- PATIENT INFO (DARK BOX) --------
    patient_table = Table(
        [
            ["Patient ID", patient_id],
            ["Age", str(age)],
            ["Sex", sex],
            ["Generated On", generated_on],
        ],
        colWidths=[170, 250]
    )

    patient_table.setStyle(TableStyle([
        ("GRID", (0,0), (-1,-1), 1, colors.black),
        ("BACKGROUND", (0,0), (0,-1), colors.lightgrey),
        ("PADDING", (0,0), (-1,-1), 10),
    ]))

    elements.append(Paragraph("<b>Patient Information</b>", styles["Heading2"]))
    elements.append(Spacer(1, 8))
    elements.append(patient_table)
    elements.append(Spacer(1, 20))

    # -------- AI RESULTS --------
    results_table = Table(
        [
            ["Prediction", prediction],
            ["Confidence (%)", f"{confidence:.2f}"],
            ["Risk Level", risk],
            ["Estimated MMSE Score", str(mmse)],
        ],
        colWidths=[200, 220]
    )

    results_table.setStyle(TableStyle([
        ("GRID", (0,0), (-1,-1), 1, colors.black),
        ("BACKGROUND", (0,0), (0,-1), colors.lightgrey),
        ("PADDING", (0,0), (-1,-1), 10),
    ]))

    elements.append(Paragraph("<b>AI Screening Results</b>", styles["Heading2"]))
    elements.append(Spacer(1, 8))
    elements.append(results_table)
    elements.append(Spacer(1, 20))

    # -------- CLINICAL INTERPRETATION --------
    small_text = ParagraphStyle("small", fontSize=10, leading=13)

    elements.append(Paragraph("<b>Clinical Interpretation</b>", styles["Heading2"]))
    elements.append(Spacer(1, 6))

    bullets = [ListItem(Paragraph(p, small_text)) for p in interpretation_points]
    elements.append(ListFlowable(bullets, bulletType="bullet"))
    elements.append(Spacer(1, 30))

    # -------- SIGNATURE AREA (LEFT, ITALICS) --------
    elements.append(Paragraph(
        "Signature:",
        styles["Normal"]
    ))
    elements.append(Spacer(1, 6))

    elements.append(Paragraph(
        "<i>Neuro Dementia AI</i><br/>--------------------",
        ParagraphStyle("sig", textColor=colors.grey)
    ))

    # -------- PAGE BORDER --------
    def draw_border(canvas, doc):
        canvas.setLineWidth(1)
        canvas.rect(
            1.2*cm, 1.2*cm,
            A4[0] - 2.4*cm,
            A4[1] - 2.4*cm
        )

    doc.build(elements, onFirstPage=draw_border, onLaterPages=draw_border)
    buffer.seek(0)
    return buffer


pdf = generate_pdf()

st.download_button(
    "Download Medical Report (PDF)",
    data=pdf,
    file_name="Neuro_Dementia_AI_Screening_Report.pdf",
    mime="application/pdf"
)
