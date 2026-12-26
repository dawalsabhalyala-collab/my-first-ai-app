import streamlit as st

def apply_luxury_styles():
    st.markdown("""
    <style>
    @import url('https://googleapis.com');

    .stApp {
        background: linear-gradient(135deg, #F5E6D3 0%, #EFE0CC 50%, #F8EFE4 100%);
        color: #064E3B;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    h1, h2, h3, .luxury-title {
        font-family: 'Playfair Display', serif !important;
        color: #064E3B !important;
        letter-spacing: -0.02em;
    }

    .store-hero {
        background: linear-gradient(135deg, #064E3B 0%, #047857 100%);
        padding: 2rem;
        border-radius: 20px;
        text-align: center;
        color: #FFFFFF;
        box-shadow: 0 20px 35px -10px rgba(6, 78, 59, 0.35);
        border: 2px solid #F59E0B;
        margin-bottom: 1.5rem;
    }
    .store-hero h1 { color: #FFFFFF !important; margin: 0; font-size: 2.3rem; }
    .store-hero p { color: #FDE68A; font-size: 1.05rem; margin-top: 0.4rem; margin-bottom: 0; }

    /* Styled Form Container */
    [data-testid="stForm"] {
        background: rgba(255, 255, 255, 0.92) !important;
        border-radius: 18px !important;
        padding: 1.6rem !important;
        border: 1.5px solid rgba(16, 185, 129, 0.35) !important;
        box-shadow: 0 14px 30px rgba(6, 78, 59, 0.08) !important;
    }

    .luxury-card {
        background: rgba(255, 255, 255, 0.92);
        border-radius: 18px;
        padding: 1.5rem;
        border: 1px solid rgba(16, 185, 129, 0.25);
        box-shadow: 0 14px 30px rgba(6, 78, 59, 0.08);
        margin-bottom: 1.2rem;
    }

    /* Crisp Readability for Inputs & Slider */
    .stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        color: #064E3B !important;
        border: 1.5px solid #10B981 !important;
        border-radius: 12px !important;
        font-weight: 500 !important;
    }
    .stTextInput input::placeholder, .stTextArea textarea::placeholder {
        color: #6B7280 !important;
        opacity: 1 !important;
    }
    label, .stWidgetLabel p, [data-testid="stTickBarMin"], [data-testid="stTickBarMax"] {
        color: #064E3B !important;
        font-weight: 700 !important;
    }

    /* Bright Emerald Luxury Button (Covers both regular & form submit buttons) */
    .stButton > button, [data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(135deg, #10B981 0%, #059669 100%) !important;
        color: #FFFFFF !important;
        border: 2px solid #F59E0B !important;
        border-radius: 12px !important;
        padding: 0.7rem 1.5rem !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        box-shadow: 0 8px 20px rgba(16, 185, 129, 0.3) !important;
        transition: all 0.2s ease !important;
        width: 100% !important;
    }
    .stButton > button p, [data-testid="stFormSubmitButton"] > button p {
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }
    .stButton > button:hover, [data-testid="stFormSubmitButton"] > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 12px 24px rgba(16, 185, 129, 0.45) !important;
    }

    /* 3D Pop-up Happy Reaction Card */
    @keyframes float3D {
        0%, 100% { transform: perspective(900px) rotateX(2deg) translateY(0px); }
        50% { transform: perspective(900px) rotateX(-2deg) translateY(-6px); }
    }
    @keyframes bounceEmoji {
        0%, 100% { transform: scale(1) rotate(0deg); }
        50% { transform: scale(1.18) rotate(6deg); }
    }
    .reaction-card-3d {
        background: linear-gradient(145deg, #FFFFFF 0%, #ECFDF5 100%);
        border: 2px solid #F59E0B;
        border-radius: 22px;
        padding: 2rem;
        text-align: center;
        box-shadow: 0 25px 50px -12px rgba(6, 78, 59, 0.25);
        animation: float3D 4s ease-in-out infinite;
        margin: 1.5rem 0;
    }
    .floating-emoji { font-size: 3.5rem; display: inline-block; animation: bounceEmoji 2s ease-in-out infinite; }
    .vip-badge {
        display: inline-block;
        background: linear-gradient(90deg, #F59E0B, #D97706);
        color: #FFFFFF;
        font-weight: 700;
        padding: 0.35rem 1rem;
        border-radius: 999px;
        font-size: 0.85rem;
        letter-spacing: 0.05em;
        margin: 0.6rem 0;
    }
    .ai-reply-box {
        background: #FFFFFF;
        border-left: 5px solid #10B981;
        padding: 1.1rem 1.3rem;
        border-radius: 12px;
        color: #064E3B;
        font-size: 1.05rem;
        line-height: 1.6;
        margin-top: 1rem;
        text-align: left;
    }

    /* Admin KPI Cards */
    .kpi-card {
        background: #FFFFFF;
        border-radius: 16px;
        padding: 1.2rem;
        border-top: 4px solid #10B981;
        box-shadow: 0 10px 25px rgba(6, 78, 59, 0.08);
        text-align: center;
    }
    .kpi-value { font-size: 2rem; font-weight: 800; color: #064E3B; }
    .kpi-label { font-size: 0.85rem; font-weight: 600; color: #047857; text-transform: uppercase; }
    </style>
    """, unsafe_allow_html=True)
