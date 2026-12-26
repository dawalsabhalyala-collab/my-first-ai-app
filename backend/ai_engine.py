import json
import os
import re
import streamlit as st
from groq import Groq

PREFERRED_MODELS = [
    "llama-3.1-8b-instant",
    "llama-3.3-70b-versatile",
    "gemma2-9b-it"
]

def _get_api_key() -> str:
    env_key = os.getenv("GROQ_API_KEY", "").strip()
    if env_key:
        return env_key
    try:
        return st.secrets.get("GROQ_API_KEY", "").strip()
    except Exception:
        return ""

@st.cache_resource(show_spinner=False)
def _get_cached_client_and_model(api_key: str):
    client = Groq(api_key=api_key)
    try:
        available = {m.id for m in client.models.list().data}
        for candidate in PREFERRED_MODELS:
            if candidate in available:
                return client, candidate
    except Exception:
        pass
    return client, "llama-3.1-8b-instant"

def _fallback_analysis(name: str, rating: int, feedback: str) -> dict:
    sentiment = "Positive" if rating >= 4 else ("Neutral" if rating == 3 else "Negative")
    csat = min(100, max(15, rating * 19 + (5 if len(feedback) > 20 else 0)))
    return {
        "Language": "English",
        "Sentiment": sentiment,
        "CSAT": csat,
        "Topic": "Guest Experience",
        "Owner Action": "Follow up personally with guest feedback and review shift operations.",
        "AI Reply": f"Thank you so much, {name}! Your thoughtful words mean the world to our team, and we look forward to welcoming you back soon."
    }

def analyze_feedback(customer_name: str, rating: int, feedback_text: str, shop_name: str) -> dict:
    api_key = _get_api_key()
    if not api_key:
        return _fallback_analysis(customer_name, rating, feedback_text)

    try:
        client, model_name = _get_cached_client_and_model(api_key)

        system_prompt = f"""You are the Hospitality Director for "{shop_name}".
Return ONLY valid JSON with keys:
- "Language": "English", "Hindi", "Hinglish", or "Kannada".
- "Sentiment": "Positive", "Neutral", or "Negative".
- "CSAT": Integer 1-100.
- "Topic": 2-3 word category.
- "Owner Action": One 1-sentence practical action for the owner.
- "AI Reply": Heartwarming luxury reply to {customer_name} in the EXACT SAME LANGUAGE used by the customer."""

        user_prompt = f"Name: {customer_name} | Rating: {rating}/5 | Feedback: {feedback_text}"

        completion = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.4,
            max_tokens=260
        )

        raw = completion.choices[0].message.content.strip()
        match = re.search(r"\{.*\}", raw, re.DOTALL)
        parsed = json.loads(match.group(0) if match else raw)

        return {
            "Language": parsed.get("Language", "English"),
            "Sentiment": parsed.get("Sentiment", "Positive" if rating >= 4 else "Negative"),
            "CSAT": int(parsed.get("CSAT", rating * 20)),
            "Topic": parsed.get("Topic", "Store Experience"),
            "Owner Action": parsed.get("Owner Action", "Review customer notes during team briefing."),
            "AI Reply": parsed.get("AI Reply", f"Thank you {customer_name} for visiting {shop_name}!")
        }
    except Exception:
        return _fallback_analysis(customer_name, rating, feedback_text)
