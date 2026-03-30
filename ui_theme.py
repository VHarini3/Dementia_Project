import streamlit as st

def apply_dark_medical_theme():
    st.markdown(
        """
        <style>

        /* ================= ROOT ================= */
        html, body {
            background-color: #FFFFFF !important;
            color: #020617 !important;
            font-family: Inter, system-ui, sans-serif;
        }

        /* Main content */
        .stApp {
            background-color: #FFFFFF !important;
        }

        /* ================= SIDEBAR ================= */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #020617, #020617) !important;
            border-right: 1px solid #1E293B;
        }

        /* Sidebar text */
        section[data-testid="stSidebar"] * {
            color: #E5E7EB !important;
            font-weight: 500;
        }

        /* Sidebar selected item */
        section[data-testid="stSidebar"] a[aria-selected="true"] {
            background: rgba(14,165,233,0.15) !important;
            border-radius: 8px;
        }

        /* ================= HEADERS ================= */
        h1 {
            color: #0EA5E9 !important;
            font-size: 48px;
            font-weight: 700;
            text-shadow: 0 0 16px rgba(14,165,233,0.45);
        }

        h2, h3 {
            color: #020617 !important;
        }

        /* ================= BUTTONS ================= */
        .stButton > button {
            background: #0EA5E9 !important;
            color: #020617 !important;
            border-radius: 10px;
            font-weight: 600;
            padding: 0.55em 1.4em;
            box-shadow: 0 0 10px rgba(14,165,233,0.45);
            border: none;
        }

        /* ================= INPUTS ================= */
        input, textarea, select {
            background-color: #FFFFFF !important;
            color: #020617 !important;
            border: 1px solid #CBD5E1 !important;
            border-radius: 8px;
        }

        /* ================= FLOW CIRCLES ================= */
        .flow-node {
            width: 140px;
            height: 140px;
            border-radius: 50%;
            background: radial-gradient(circle at top, #020617, #000000);
            border: 2px solid #0EA5E9;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            box-shadow:
                0 0 18px rgba(14,165,233,0.45),
                inset 0 0 12px rgba(14,165,233,0.15);
        }

        .flow-node-title {
            color: #FFFFFF;
            font-size: 16px;
            font-weight: 600;
            text-shadow: 0 0 8px rgba(255,255,255,0.35);
        }

        .flow-node-sub {
            color: #CBD5E1;
            font-size: 12px;
            margin-top: 4px;
        }

        /* ================= CONNECTORS (STATIC) ================= */
        .flow-connector {
            width: 36px;
            height: 2px;
            background: linear-gradient(90deg, #38BDF8, #0EA5E9);
            box-shadow: 0 0 8px rgba(14,165,233,0.6);
        }

        </style>
        """,
        unsafe_allow_html=True
    )
