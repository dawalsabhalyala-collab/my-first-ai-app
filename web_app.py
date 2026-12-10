import streamlit as st
import json
import pandas as pd
from groq import Groq

# Page Config - Pro SaaS Look
st.set_page_config(page_title="ReviewPulse AI | Enterprise Analytics", page_icon="⚡", layout="wide")

# Custom CSS for Modern UI Polish
st.markdown("""
    <style>
    .main-header {font-size: 2.3rem; font-weight: 700; color: #FFFFFF; margin-bottom: 0;}
    .sub-header {font-size: 1rem; color: #9CA3AF; margin-bottom: 1.5rem;}
    .reply-box {background-color: #1E293B; padding: 15px; border-radius: 8px; border-left: 4px solid #3B82F6;}
    </style>
""", unsafe_allow_html=True)

def analyze_review_saas(review_text, api_key):
    try:
        client = Groq(api_key=api_key.strip())
        models_list = client.models.list()
        active_model = "llama3-8b-8192"
        for m in models_list.data:
            mid = m.id.lower()
            if ("llama" in mid or "qwen" in mid or "gemma" in mid or "gpt" in mid) and "whisper" not in mid and "guard" not in mid:
                active_model = m.id
                break

        system_instruction = (
            "You are an enterprise customer intelligence AI. Analyze the review and output strictly valid JSON with keys: "
            '"Sentiment" (Positive, Negative, or Neutral), '
            '"Score" (integer from 1 to 100 representing satisfaction), '
            '"Topic" (2-3 words category), '
            '"Action" (1 sentence internal business action), '
            '"CustomerReply" (2 sentences polite, professional response to send to the customer).'
        )
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": review_text}
            ],
            model=active_model,
            temperature=0.2,
            response_format={"type": "json_object"}
        )
        return json.loads(chat_completion.choices[0].message.content)
    except Exception as e:
        return {
            "Sentiment": "Neutral",
            "Score": 50,
            "Topic": "System Notice",
            "Action": "Verify API configuration.",
            "CustomerReply": f"Thank you for your feedback. (Log: {str(e)})"
        }

if "review_history" not in st.session_state:
    st.session_state.review_history = []
if "sample_text" not in st.session_state:
    st.session_state.sample_text = ""

# --- PRO SAAS SIDEBAR ---
with st.sidebar:
    st.markdown("## ⚡ ReviewPulse AI")
    st.caption("Enterprise Customer Intelligence Suite v2.4")
    st.markdown("---")
    
    st.markdown("### 🧪 Quick Demo Presets")
    st.caption("Click any sample to test instant AI extraction:")
    if st.button("🍔 Restaurant Delivery (Mixed)", use_container_width=True):
        st.session_state.sample_text = "The biryani was hot and delicious, but the delivery arrived 40 minutes late and the packaging was leaking."
    if st.button("📱 Mobile App Bug (Negative)", use_container_width=True):
        st.session_state.sample_text = "Ever since the new update, the payment page keeps crashing. Very frustrating experience!"
    if st.button("🛍️ E-Commerce Order (Positive)", use_container_width=True):
        st.session_state.sample_text = "Super fast next-day delivery! The fabric quality is premium and fits perfectly. Will definitely order again."
        
    st.markdown("---")
    groq_api_key = st.secrets.get("GROQ_API_KEY", "")
    if not groq_api_key:
        groq_api_key = st.text_input("Workspace API Key:", type="password")
    
    st.markdown("### 🟢 System Telemetry")
    st.caption("• Engine: Neural NLP Cloud\n• Latency: < 0.8s\n• Uptime: 99.9% Active")

# --- MAIN HEADER ---
st.markdown('<p class="main-header">⚡ ReviewPulse AI — Customer Intelligence</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Transform raw customer feedback into actionable revenue insights & automated responses.</p>', unsafe_allow_html=True)

col1, col2 = st.columns([1, 1.1], gap="large")

with col1:
    st.subheader("📥 Customer Feedback Input")
    user_review = st.text_area(
        "Paste customer review, support ticket, or survey response:",
        value=st.session_state.sample_text,
        placeholder="Enter customer feedback here or select a Quick Demo Preset from the left sidebar...",
        height=190
    )
    
    b_col1, b_col2 = st.columns([2, 1])
    with b_col1:
        trigger_btn = st.button("✨ Analyze Feedback", type="primary", use_container_width=True)
    with b_col2:
        if st.button("🗑️ Clear", use_container_width=True):
            st.session_state.sample_text = ""
            st.rerun()

with col2:
    st.subheader("📊 Intelligence Report")
    if trigger_btn:
        if not groq_api_key:
            st.error("Workspace API Key missing. Configure it in the sidebar.")
        elif user_review.strip() == "":
            st.warning("Please enter feedback text or pick a sample from the sidebar.")
        else:
            with st.spinner("Running neural sentiment & intent analysis..."):
                data = analyze_review_saas(user_review, groq_api_key)
                
            sentiment = data.get("Sentiment", "Neutral")
            score = data.get("Score", 50)
            topic = data.get("Topic", "General")
            action = data.get("Action", "Review logged.")
            reply = data.get("CustomerReply", "Thank you for reaching out.")
            
            st.session_state.review_history.append({
                "Feedback": user_review,
                "Sentiment": sentiment,
                "CSAT Score": score,
                "Category": topic,
                "Recommended Action": action,
                "Draft Reply": reply
            })
            
            m1, m2, m3 = st.columns(3)
            emoji = "😊" if "pos" in sentiment.lower() else ("😡" if "neg" in sentiment.lower() else "😐")
            m1.metric("Sentiment", f"{emoji} {sentiment}")
            m2.metric("CSAT Score", f"{score}/100")
            m3.metric("Category", topic)
            
            st.info(f"**📌 Internal Action Plan:** {action}")
            st.markdown("**✉️ Ready-to-Send Customer Reply:**")
            st.markdown(f'<div class="reply-box">{reply}</div>', unsafe_allow_html=True)
    else:
        st.info("👈 Paste a review or click a **Quick Demo Preset** on the left, then click **Analyze Feedback**.")

# --- ANALYTICS & LEDGER SECTION ---
st.markdown("---")
st.subheader("📈 Live Session Analytics & Audit Ledger")

if st.session_state.review_history:
    df = pd.DataFrame(st.session_state.review_history)
    
    # Top KPI Bar
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Total Analyzed", len(df))
    k2.metric("Avg CSAT Score", f"{int(df['CSAT Score'].mean())}%")
    k3.metric("Positive", len(df[df['Sentiment'].str.lower().str.contains('pos')]))
    k4.metric("Negative / Alert", len(df[df['Sentiment'].str.lower().str.contains('neg')]))
    
    c_chart, c_table = st.columns([1, 2])
    with c_chart:
        st.caption("Sentiment Distribution")
        st.bar_chart(df["Sentiment"].value_counts())
    with c_table:
        st.caption("Processed Feedback Log")
        st.dataframe(df[["Sentiment", "CSAT Score", "Category", "Feedback"]], use_container_width=True, height=220)
        
    csv_data = df.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Export Full Intelligence Report (CSV)", data=csv_data, file_name="ReviewPulse_AI_Report.csv", mime="text/csv", use_container_width=True)
else:
    st.caption("No session data yet. Analyze feedback above to generate live charts and exportable reports.")
