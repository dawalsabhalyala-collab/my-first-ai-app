python -c '
from pathlib import Path
base = "https://reviewpulse-3d-luxury" + ".streamlit.app"
admin = base + "/?page=admin"

readme = f"""# ✨ ReviewPulse 3D Luxury — AI Hospitality & Table Loyalty SaaS

> **Turn a simple store QR-code feedback form into a high-value B2B SaaS platform** combining private AI-powered guest recovery, multilingual hospitality replies, and an interactive HTML5 Table Party Lounge.

---

## 🌐 Direct Live Links (1-Click Open)
* **🌟 Public Customer QR Portal:** <{[base](https://reviewpulse-3d-luxury.streamlit.app)}>
* **🔐 Secret Owner Admin Dashboard:** <{[admin](https://reviewpulse-3d-luxury.streamlit.app)}>  
  *(Demo Login — Username: `admin` | Passcode: `admin123`)*

---

## 🎯 Key Features & Modular Architecture
1. **Multilingual Groq AI Engine (`backend/ai_engine.py`)**:
   * Auto-detects active Groq LLM models (`llama-3.1-8b-instant` / `llama-3.3-70b-versatile`) with cached fast inference.
   * Detects customer language (**English, Hindi, Hinglish, and Kannada**) and crafts a heartwarming luxury response in the exact same language.
   * Extracts **Sentiment**, **CSAT Score (1–100)**, **Topic**, and a **1-Sentence Owner Action Plan**.
2. **3D Luxury UI/UX (`frontend/styles.py`, `frontend/user_page.py`)**:
   * Warm Almond (`#F5E6D3`), Deep Forest Green (`#064E3B`), and Antique Gold (`#F59E0B`) aesthetic with CSS 3D floating reaction cards.
3. **Interactive HTML5 Table Party Lounge (`games/`)**:
   * **💸 Bill Kaun Dega? Roulette:** Custom 2–8 player wheel with Web Audio tick-tick sound synthesis to decide who pays the bill.
   * **🌶️ Spicy Truth & Dare:** Party icebreakers with a *Chicken Out* penalty mode.
   * **💣 Smart Turn-Based Pass The Bomb:** Fair turn-passing countdown with heartbeat audio and explosion alerts.
4. **Owner Intelligence Hub (`frontend/admin_page.py`)**:
   * Real-time Store Branding Editor, 4 KPI Cards, Sentiment Analytics, Priority Action Alerts, and 1-click CSV Report Download.

---

## 🛠️ Tech Stack
`Python` • `Streamlit` • `Groq Cloud LLM` • `Pandas` • `HTML5 Canvas` • `CSS3 3D` • `Web Audio API`
"""
Path("README.md").write_text(readme, encoding="utf-8")
print("README CREATED!")
'
git pull --rebase
git add README.md
git commit -m "Fix exact live Customer and Admin links in README"
git push
