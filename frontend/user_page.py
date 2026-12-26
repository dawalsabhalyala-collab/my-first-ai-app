import streamlit as st
from backend.database import get_branding, add_review
from backend.ai_engine import analyze_feedback
from frontend.game_component import render_fun_zone

RATING_LABELS = {
    1: "😞 1 Star — Needs Attention",
    2: "😕 2 Stars — Below Expectations",
    3: "🙂 3 Stars — Good Experience",
    4: "😄 4 Stars — Loved It!",
    5: "🤩 5 Stars — Pure Luxury Perfection!"
}

def render_user_page():
    branding = get_branding()

    st.markdown(f"""
    <div class="store-hero">
        <h1>✨ {branding['shop_name']}</h1>
        <p>{branding['tagline']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("💬 Share Your Experience With Us")
    st.caption("Your private note goes directly to our founder & hospitality team.")

    with st.form("customer_feedback_form", clear_on_submit=True):
        name = st.text_input("Your Full Name", placeholder="e.g., Ananya Rao")
        rating = st.select_slider(
            "How was your visit today?",
            options=[1, 2, 3, 4, 5],
            value=5,
            format_func=lambda x: RATING_LABELS[x]
        )
        feedback = st.text_area(
            "Tell us what you loved or how we can make your next visit magical",
            placeholder="Write in English, Hindi, Hinglish, or Kannada...",
            height=110
        )
        submitted = st.form_submit_button("✨ Send Private Feedback & Unlock VIP Perk")

    if submitted:
        if not name.strip() or not feedback.strip():
            st.warning("Please enter both your name and a short message so we can thank you properly!")
        else:
            with st.spinner("Crafting your personal thank-you note..."):
                ai_result = analyze_feedback(name.strip(), rating, feedback.strip(), branding["shop_name"])
                record = {
                    "Customer Name": name.strip(),
                    "Rating": rating,
                    "Feedback": feedback.strip(),
                    **ai_result
                }
                add_review(record)
                st.session_state["last_reaction"] = record

    if "last_reaction" in st.session_state:
        res = st.session_state["last_reaction"]
        emoji = "🥳" if res["Rating"] >= 4 else ("💛" if res["Rating"] == 3 else "🙏")
        st.markdown(f"""
        <div class="reaction-card-3d">
            <div class="floating-emoji">{emoji}</div>
            <div><span class="vip-badge">🌟 VIP GUEST RECOGNIZED • {res['Language'].upper()}</span></div>
            <h2 style="margin: 0.4rem 0;">Thank You, {res['Customer Name']}!</h2>
            <div class="ai-reply-box">
                <strong>Message from {branding['shop_name']} Management:</strong><br/>
                {res['AI Reply']}
            </div>
        </div>
        """, unsafe_allow_html=True)

    render_fun_zone()
