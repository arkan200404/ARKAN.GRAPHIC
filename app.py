import streamlit as st
import base64
import os

# ڕێکخستنی لاپەڕە
st.set_page_config(page_title="ARKAN.GRAPHIC | Official", page_icon="🎨", layout="centered")

# --- کۆدێکی جادوویی بۆ شاردنەوەی هەموو شتە زیادەکانی ستریملیت (Header, Menu, Footer) ---
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            .stAppDeployButton {display:none;}
            #stDecoration {display:none;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)

# --- ستایل و دیزاینی مۆبایل ---
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        color: white;
    }
    .logo-container {
        display: flex;
        justify-content: center;
        margin-top: 10px;
    }
    .logo-img {
        width: 160px;
        height: 160px;
        border-radius: 50%;
        object-fit: cover;
        border: 3px solid #a445ff;
        box-shadow: 0 0 25px #a445ff;
    }
    .title-text {
        text-align: center;
        font-size: 2.2rem;
        font-weight: 900;
        margin: 10px 0;
        background: linear-gradient(to right, #fff, #a445ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .stLinkButton>a {
        width: 100% !important;
        border-radius: 15px !important;
        height: 3.5em !important;
        background: rgba(255, 255, 255, 0.1) !important;
        backdrop-filter: blur(10px) !important;
        color: white !important;
        border: 1px solid rgba(164, 69, 255, 0.5) !important;
        font-weight: bold !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        margin-bottom: 12px !important;
        transition: 0.3s !important;
    }
    .stLinkButton>a:hover {
        background: #a445ff !important;
        color: black !important;
    }
    .audio-player {
        width: 100%;
        margin-bottom: 20px;
        filter: invert(1);
        opacity: 0.6;
    }
    </style>
    """, unsafe_allow_html=True)

# پیشاندانی لۆگۆ
if os.path.exists("logo.png"):
    with open("logo.png", "rb") as f:
        img_b64 = base64.b64encode(f.read()).decode()
        st.markdown(f'<div class="logo-container"><img src="data:image/png;base64,{img_b64}" class="logo-img"></div>', unsafe_allow_html=True)

st.markdown("<h1 class='title-text'>ARKAN.GRAPHIC</h1>", unsafe_allow_html=True)

# میوزیک پلەیەر
music_file = "audio mp3.MP3"
if os.path.exists(music_file):
    with open(music_file, "rb") as f:
        m_b64 = base64.b64encode(f.read()).decode()
        st.markdown(f"""
            <div style="text-align: center;">
                <p style="font-size: 0.8rem; color: #00fff2; margin-bottom: 5px;">🎵 Play Background Music</p>
                <audio controls class="audio-player">
                    <source src="data:audio/mp3;base64,{m_b64}" type="audio/mp3">
                </audio>
            </div>
        """, unsafe_allow_html=True)

# دوگمەکان
st.link_button("📸 Instagram", "https://www.instagram.com/arkan.graphicc/", use_container_width=True)
st.link_button("👻 Snapchat", "https://www.snapchat.com/add/arkan.graphic", use_container_width=True)
st.link_button("💬 Telegram Channel", "https://t.me/arkangraphic011", use_container_width=True)
st.link_button("🎵 TikTok Account", "https://www.tiktok.com/@arkan.graphic", use_container_width=True)

st.markdown("<br><p style='text-align: center; font-size: 0.7rem; color: #666;'>© 2026 ARKAN.GRAPHIC</p>", unsafe_allow_html=True)
