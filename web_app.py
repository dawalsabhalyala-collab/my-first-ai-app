import streamlit as st
import json
import pandas as pd
from groq import Groq

def call_cloud_ai_analyzer(review_text, api_key):
    try:
        client = Groq(api_key=api_key.strip())
        
        # Groq se khud hi active models ki list mangwana
        models_list = client.models.list()
        active_model = "llama3-8b-8192" # backup default
        
        for m in models_list.data:
            mid = m.id.lower()
            if ("llama" in mid or "qwen" in mid or "gemma" in mid or "gpt" in mid) and "whisper" not in mid and "guard" not in mid:
                active_model = m.id
                break

        system_instruction = (
            "Analyze the customer review and output strictly valid JSON with keys: "
            '"Sentiment" (Positive, Negative, or Neutral), "Topic" (2-3 words), and "Suggestion" (1-2 sentences).'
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
        raw_res = chat_completion.choices[0].message.content
        return json.loads(raw_res)
    except Exception as e:
        return {"Sentiment": "Neutral", "Topic": "Notice", "Suggestion": f"Error: {str(e)}"}

if "review_history" not in st.session_state:
    st.session_state.review_history = []

st.set_page_config(page_title="Enterprise AI Dashboard Pro", page_icon="🤖", layout="wide")

with st.sidebar:
    st.title("👨‍💻 Developer Hub")
    st.info("**Dawalsab A. Halyala**\n\nBSc CS AI Cloud Architect")
    st.markdown("---")
    groq_api_key = st.secrets.get("GROQ_API_KEY", "")
    if not groq_api_key:
        groq_api_key = st.text_input("Enter Groq API Key:", type="password")
    st.success("**Status:** 24/7 Cloud Live\n**Cost:** ₹0 / Free Tier")

st.title("🤖 Advanced Enterprise AI Customer Review Analyzer Pro")
st.caption("🚀 24/7 Cloud Automated Data Parsing Ecosystem")
st.markdown("---")

col1, col2 = st.columns(2)
with col1:
    st.subheader("📋 Input Feedback Channel")
    user_review = st.text_area("Paste customer text below:", height=180)
    trigger_btn = st.button("🚀 Execute Cloud Extraction", type="primary", use_container_width=True)

with col2:
    st.subheader("📊 Live Analysis Report")
    if trigger_btn:
        if not groq_api_key:
            st.error("Please enter your Groq API Key in the left sidebar first!")
        elif user_review.strip() == "":
            st.warning("Please enter a valid review text!")
        else:
            with st.spinner("Analyzing on 24/7 Cloud Servers..."):
                ai_data = call_cloud_ai_analyzer(user_review, groq_api_key)
            sentiment = ai_data.get("Sentiment", "Neutral")
            topic = ai_data.get("Topic", "General Feedback")
            suggestion = ai_data.get("Suggestion", "Analyzed.")
            st.session_state.review_history.append({
                "Review Text": user_review, "Sentiment": sentiment, "Core Topic": topic, "Action Plan": suggestion
            })
            if "positive" in sentiment.lower():
                st.metric("Detected Sentiment", f"😊 {sentiment}")
                st.success(f"**Core Topic:** {topic}")
            elif "negative" in sentiment.lower():
                st.metric("Detected Sentiment", f"😡 {sentiment}")
                st.error(f"**Core Topic:** {topic}")
            else:
                st.metric("Detected Sentiment", f"😐 {sentiment}")
                st.warning(f"**Core Topic:** {topic}")
            st.info(f"**🎯 Strategic Action Suggestion:**\n\n{suggestion}")

st.markdown("---")
st.subheader("🗃️ Enterprise Review History Ledger")
if st.session_state.review_history:
    df_history = pd.DataFrame(st.session_state.review_history)
    st.dataframe(df_history, use_container_width=True)
    csv_all = df_history.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Download Complete History (CSV)", data=csv_all, file_name="AI_Review_Report.csv", mime="text/csv", use_container_width=True)
