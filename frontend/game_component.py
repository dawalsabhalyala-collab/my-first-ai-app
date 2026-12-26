from pathlib import Path
import streamlit.components.v1 as components

def render_fun_zone():
    games_dir = Path(__file__).resolve().parent.parent / "games"
    html_code = (games_dir / "fun_zone.html").read_text(encoding="utf-8")
    css_code = (games_dir / "style.css").read_text(encoding="utf-8")
    js_code = (games_dir / "script.js").read_text(encoding="utf-8")

    full_bundle = html_code.replace("</head>", f"<style>{css_code}</style></head>").replace("</body>", f"<script>{js_code}</script></body>")
    components.html(full_bundle, height=720)
