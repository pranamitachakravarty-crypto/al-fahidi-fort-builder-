import base64
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).parent
MIME = {".png": "image/png", ".jpg": "image/jpeg"}


@st.cache_data
def build_game() -> str:
    # Streamlit shows the game in a sandboxed frame that can't fetch local files, so the images are inlined.
    html = (ROOT / "game.html").read_text(encoding="utf-8")
    for f in sorted((ROOT / "assets").iterdir()):
        if f.suffix in MIME:
            data = base64.b64encode(f.read_bytes()).decode()
            html = html.replace(f"assets/{f.name}", f"data:{MIME[f.suffix]};base64,{data}")
    assert "assets/" not in html, "an image referenced in game.html is missing from assets/"
    return html


st.set_page_config(page_title="Al Fahidi Fort Builder", page_icon="🏰", layout="centered")
components.html(build_game(), height=3000, scrolling=False)  # tall enough with every section unfolded; no inner scrollbar

with st.expander("About this model"):
    st.markdown(
        "A virtual model of the fort-builder interactive at Al Fahidi Fort Museum, Dubai. "
        "Toy towers placed on the table rise as fort towers in the desert; once three or more "
        "enclose space, walls close around them and an oasis grows inside.\n\n"
        "**Interpretive choices:** which toy colour builds which tower, the oasis contents, and the "
        "wall-closing rule (the outer boundary of all towers) are our reconstruction, since the exhibit's "
        "own rules are not published. Images were generated with ChatGPT from a written art brief."
    )
