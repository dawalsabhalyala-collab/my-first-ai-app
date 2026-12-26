import streamlit as st
from frontend.styles import apply_luxury_styles
from frontend.user_page import render_user_page
from frontend.admin_page import render_admin_page

st.set_page_config(
    page_title="ReviewPulse 3D Luxury",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

apply_luxury_styles()

# Clean URL Query Parameter Routing (?page=admin vs default User Portal)
route = st.query_params.get("page", "user").lower().strip()

if route == "admin":
    render_admin_page()
else:
    render_user_page()
