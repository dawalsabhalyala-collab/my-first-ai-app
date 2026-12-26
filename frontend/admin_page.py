import streamlit as st
from backend.database import get_branding, update_branding, get_reviews_df

ADMIN_USER = "admin"
ADMIN_PASS = "admin123"

def render_admin_page():
    if "admin_authenticated" not in st.session_state:
        st.session_state.admin_authenticated = False

    # Login Gate
    if not st.session_state.admin_authenticated:
        st.markdown("""
        <div class="store-hero">
            <h1>🔐 Owner Intelligence Hub</h1>
            <p>ReviewPulse 3D Luxury • Executive Command Center</p>
        </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown('<div class="luxury-card">', unsafe_allow_html=True)
            st.subheader("Executive Login")
            user = st.text_input("Admin Username", placeholder="admin")
            pwd = st.text_input("Passcode", type="password", placeholder="••••••••")
            if st.button("Unlock Analytics Hub"):
                if user == ADMIN_USER and pwd == ADMIN_PASS:
                    st.session_state.admin_authenticated = True
                    st.rerun()
                else:
                    st.error("Invalid credentials. Access denied.")
            st.markdown('</div>', unsafe_allow_html=True)
        return

    # Authenticated Dashboard
    branding = get_branding()
    df = get_reviews_df()

    top_col1, top_col2 = st.columns([4, 1])
    with top_col1:
        st.markdown(f"## 📊 {branding['shop_name']} — Owner Intelligence Hub")
    with top_col2:
        if st.button("🚪 Logout"):
            st.session_state.admin_authenticated = False
            st.rerun()

    # Live Store Branding Editor
    with st.expander("🎨 Live Store Branding Settings (Updates Customer QR Portal Instantly)", expanded=False):
        with st.form("branding_form"):
            b_col1, b_col2 = st.columns(2)
            new_name = b_col1.text_input("Store / Cafe Name", value=branding["shop_name"])
            new_tagline = b_col2.text_input("Luxury Tagline", value=branding["tagline"])
            if st.form_submit_button("💾 Save & Publish Live Branding"):
                update_branding(new_name, new_tagline)
                st.success("Live store branding updated!")
                st.rerun()

    # 4 KPI Metric Cards
    total_reviews = len(df)
    avg_csat = round(df["CSAT"].mean(), 1) if total_reviews else 0
    happy_guests = int((df["Sentiment"] == "Positive").sum()) if total_reviews else 0
    complaints = int((df["Sentiment"] == "Negative").sum()) if total_reviews else 0

    k1, k2, k3, k4 = st.columns(4)
    k1.markdown(f'<div class="kpi-card"><div class="kpi-label">Total Reviews</div><div class="kpi-value">{total_reviews}</div></div>', unsafe_allow_html=True)
    k2.markdown(f'<div class="kpi-card"><div class="kpi-label">Avg CSAT Score</div><div class="kpi-value">{avg_csat}%</div></div>', unsafe_allow_html=True)
    k3.markdown(f'<div class="kpi-card"><div class="kpi-label">Happy Guests</div><div class="kpi-value">{happy_guests}</div></div>', unsafe_allow_html=True)
    k4.markdown(f'<div class="kpi-card"><div class="kpi-label">Complaints</div><div class="kpi-value">{complaints}</div></div>', unsafe_allow_html=True)

    st.markdown("<br/>", unsafe_allow_html=True)

    # Charts & Priority Action Alerts
    c1, c2 = st.columns([1.2, 1.8])
    with c1:
        st.markdown('<div class="luxury-card">', unsafe_allow_html=True)
        st.subheader("📈 Sentiment Breakdown")
        if total_reviews:
            sent_counts = df["Sentiment"].value_counts()
            st.bar_chart(sent_counts, color="#10B981")
        else:
            st.info("No feedback data yet.")
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="luxury-card">', unsafe_allow_html=True)
        st.subheader("⚡ Priority Owner Action Alerts")
        if total_reviews:
            for _, row in df.head(4).iterrows():
                badge = "🔴" if row["Sentiment"] == "Negative" else ("🟡" if row["Sentiment"] == "Neutral" else "🟢")
                st.markdown(f"**{badge} [{row['Topic']}] ({row['Customer Name']} — {row['Rating']}★):** {row['Owner Action']}")
        else:
            st.info("Action items will appear here automatically.")
        st.markdown('</div>', unsafe_allow_html=True)

    # Searchable Ledger + 1-Click CSV Export
    st.markdown('<div class="luxury-card">', unsafe_allow_html=True)
    s_col1, s_col2 = st.columns([3, 1])
    with s_col1:
        search_q = st.text_input("🔍 Search Feedback, Topic, Language, or Customer", placeholder="Type keyword...")
    with s_col2:
        st.markdown("<br/>", unsafe_allow_html=True)
        csv_bytes = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download CSV Report",
            data=csv_bytes,
            file_name="ReviewPulse_Intelligence_Report.csv",
            mime="text/csv"
        )

    filtered_df = df
    if search_q.strip():
        mask = df.apply(lambda r: search_q.lower() in str(r.values).lower(), axis=1)
        filtered_df = df[mask]

    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)
