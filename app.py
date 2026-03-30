from utils.session import init_session
init_session()

import streamlit as st
import streamlit.components.v1 as components
from ui_theme import apply_dark_medical_theme

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Neuro Dementia AI",
    layout="wide"
)

apply_dark_medical_theme()

# --------------------------------------------------
# LANDING UI (HTML + JS)
# --------------------------------------------------
components.html(
"""
<!DOCTYPE html>
<html>
<head>
<style>
body {
    margin: 0;
    padding: 0;
    background: #ffffff;
    font-family: Inter, sans-serif;
}

/* -------- TITLE -------- */
.title {
    text-align: center;
    font-size: 48px;
    font-weight: 700;
    color: #0EA5E9;
    margin-top: 20px;
    text-shadow: 0 0 16px rgba(14,165,233,0.45);
}

.subtitle {
    text-align: center;
    font-size: 16px;
    color: #64748B;
    margin-bottom: 10px;
}

/* -------- EEG -------- */
#eeg {
    width: 100%;
    height: 180px;
}

/* -------- FLOW -------- */
.flow {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 40px;
    margin-top: 10px;
}

.node {
    width: 135px;
    height: 135px;
    border-radius: 50%;
    background: radial-gradient(circle at top, #020617, #020617);
    border: 2px solid #0EA5E9;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    color: white;
    box-shadow:
        0 0 22px rgba(14,165,233,0.45),
        inset 0 0 18px rgba(14,165,233,0.25);
    transition: all 0.35s ease;
}

.node:hover {
    transform: scale(1.08);
    box-shadow:
        0 0 45px rgba(14,165,233,0.85),
        inset 0 0 25px rgba(14,165,233,0.4);
}

.node-title {
    font-size: 15px;
    font-weight: 600;
}

.node-label {
    font-size: 12px;
    color: #CBD5E1;
    margin-top: 4px;
}

/* -------- CONNECTOR (STATIC) -------- */
.connector {
    width: 40px;
    height: 2px;
    background: #38BDF8;
    opacity: 0.6;
}
</style>
</head>

<body>

<div class="title">Neuro Dementia AI</div>
<div class="subtitle">An EEG-Based AI-Assisted Dementia Screening System</div>

<canvas id="eeg"></canvas>

<div class="flow">
    <div class="node">
        <div class="node-title">Upload</div>
        <div class="node-label">EEG Signal</div>
    </div>

    <div class="connector"></div>

    <div class="node">
        <div class="node-title">Visualize</div>
        <div class="node-label">Brain Waves</div>
    </div>

    <div class="connector"></div>

    <div class="node">
        <div class="node-title">Diagnosis</div>
        <div class="node-label">AI Analysis</div>
    </div>

    <div class="connector"></div>

    <div class="node">
        <div class="node-title">Report</div>
        <div class="node-label">Clinical Summary</div>
    </div>
</div>

<script>
/* -------- SLOW MEDICAL EEG -------- */
const canvas = document.getElementById("eeg");
const ctx = canvas.getContext("2d");

function resize() {
    canvas.width = window.innerWidth;
    canvas.height = 180;
}
resize();
window.onresize = resize;

let t = 0;

function drawEEG() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    ctx.beginPath();
    ctx.strokeStyle = "#0EA5E9";
    ctx.lineWidth = 2.4;
    ctx.shadowBlur = 12;
    ctx.shadowColor = "rgba(14,165,233,0.6)";

    for (let x = 0; x < canvas.width; x++) {

        /* 👇 YOUR EXACT REQUESTED WAVEFORM */
        let base =
            Math.sin((x * 0.012 + t)) * 18 +
            Math.sin((x * 0.035 + t * 0.7)) * 8;

        let noise = (Math.random() - 0.5) * 2;

        let y = canvas.height / 2 + base + noise;

        if (x === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
    }

    ctx.stroke();
    ctx.shadowBlur = 0;

    t += 0.015;   // 👈 VERY SLOW SPEED
    requestAnimationFrame(drawEEG);
}

drawEEG();
</script>

</body>
</html>
""",
height=520,
scrolling=False
)
