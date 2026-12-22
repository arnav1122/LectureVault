"""Small shared theme for the Streamlit pages."""

import streamlit as st


def apply_app_style() -> None:
    st.markdown(
        """
        <style>
        .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
            background: #1b1542; color: #f7f6ff;
        }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stSidebar"] { background: #373768; }
        [data-testid="stMain"] .block-container { max-width: 1040px; padding: 2.2rem 1rem 3rem; }
        h1, h2, h3 { color: #fff; letter-spacing: -0.025em; }
        [data-testid="stMarkdownContainer"], [data-testid="stMarkdownContainer"] p,
        [data-testid="stMarkdownContainer"] li, [data-testid="stCaptionContainer"],
        [data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p,
        [data-testid="stSidebar"] label, summary, summary p {
            color: #f3f2ff !important;
        }
        [data-testid="stMetric"] {
            background: rgba(255,255,255,.11); border: 1px solid rgba(255,255,255,.2);
            border-radius: 14px; padding: .9rem 1rem;
        }
        [data-testid="stMetricLabel"], [data-testid="stMetricValue"] { color: #fff !important; }
        .stTextInput input { background: #fff; color: #25254c; border-radius: 10px; }
        .stTextInput input::placeholder { color: #73758a; opacity: 1; }
        .stButton > button { border-radius: 10px; font-weight: 650; min-height: 2.65rem; }
        .stButton > button[kind="primary"] {
            background: #7272bd; border-color: #a3a3df; color: #fff;
        }
        [data-testid="stExpander"] {
            background: rgba(255,255,255,.08); border: 1px solid rgba(255,255,255,.2);
            border-radius: 12px;
        }
        a, a:visited { color: #d2d4ff !important; }
        hr { border-color: rgba(255, 255, 255, 0.25); }
        </style>
        """,
        unsafe_allow_html=True,
    )
