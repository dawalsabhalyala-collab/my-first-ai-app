import json
from datetime import datetime
from pathlib import Path
import pandas as pd
import streamlit as st

DATA_FILE = Path(__file__).resolve().parent.parent / "store_data.json"

DEFAULT_STATE = {
    "branding": {
        "shop_name": "The Velvet Bean & Bistro",
        "tagline": "Artisanal Coffee, Crafted Dining & Warm Hospitality"
    },
    "reviews": [
        {
            "Time": "2026-12-24 11:30",
            "Customer Name": "Aarav Sharma",
            "Rating": 5,
            "Language": "Hinglish",
            "Feedback": "Cold brew aur truffle fries ekdum mast the! Ambience bhi kaafi luxury hai.",
            "Sentiment": "Positive",
            "CSAT": 96,
            "Topic": "Coffee & Ambience",
            "Owner Action": "Maintain cold brew batch quality and feature truffle fries as a combo.",
            "AI Reply": "Shukriya Aarav ji! Aapko hamari cold brew aur truffle fries pasand aaye, yeh sunke dil khush ho gaya. Agli baar phir zaroor padhariye!"
        },
        {
            "Time": "2026-12-24 14:15",
            "Customer Name": "Priya Nair",
            "Rating": 3,
            "Language": "English",
            "Feedback": "Pasta was delicious, though the waiting time during lunch rush was slightly long.",
            "Sentiment": "Neutral",
            "CSAT": 68,
            "Topic": "Service Wait Time",
            "Owner Action": "Add an extra prep runner during the 1 PM–3 PM peak lunch window.",
            "AI Reply": "Thank you so much for your kind words about our pasta, Priya! We sincerely appreciate your patience during the lunch rush and are speeding up our kitchen workflow for your next visit."
        }
    ]
}

def _load_disk() -> dict:
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    _save_disk(DEFAULT_STATE)
    return DEFAULT_STATE

def _save_disk(data: dict):
    DATA_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

def init_db():
    if "db_data" not in st.session_state:
        st.session_state.db_data = _load_disk()

def get_branding() -> dict:
    init_db()
    return st.session_state.db_data["branding"]

def update_branding(shop_name: str, tagline: str):
    init_db()
    st.session_state.db_data["branding"] = {
        "shop_name": shop_name.strip() or "The Velvet Bean & Bistro",
        "tagline": tagline.strip() or "Artisanal Coffee & Warm Hospitality"
    }
    _save_disk(st.session_state.db_data)

def add_review(record: dict):
    init_db()
    record["Time"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    st.session_state.db_data["reviews"].insert(0, record)
    _save_disk(st.session_state.db_data)

def get_reviews_df() -> pd.DataFrame:
    init_db()
    reviews = st.session_state.db_data["reviews"]
    if not reviews:
        return pd.DataFrame(columns=[
            "Time", "Customer Name", "Rating", "Language",
            "Feedback", "Sentiment", "CSAT", "Topic", "Owner Action", "AI Reply"
        ])
    return pd.DataFrame(reviews)
