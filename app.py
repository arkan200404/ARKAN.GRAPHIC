import streamlit as st
import base64
import os

# ڕێکخستنی لاپەڕە بۆ مۆبایل و کۆمپیوتەر
st.set_page_config(page_title="ARKAN.GRAPHIC | Official", page_icon="🎨", layout="centered")

# --- ستایل و دیزاینی تایبەت بە مۆبایل (Mobile Optimized) ---
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        color: white;
    }
    .logo-container {
        display: flex;
        justify-content: center;
        margin-top: 20px;
    }
    .logo-img {
        width: 150px; /* قیاسێکی گونجاو بۆ مۆبایل */
        height: 150px;
        border-radius: 50%;
        object-fit: cover;
        border: 3px solid #a445ff;
        box-shadow: 0 0 20px #a445ff;
    }
    .title-text {
        text-align: center;
        font-size: 2rem;
        font-weight: 900;
        margin: 15px 0;
        background: linear-gradient(to right, #fff, #a445ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    /* ستایلی دوگمەکان بۆ ئەوەی لە مۆبایلدا ئاسان بن بۆ کلیک کردن */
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
    /* ستایل بۆ لێدەری میوزیکەکە */
    .audio-player {
        width: 100%;
        margin: 10px 0;
        filter: invert(1); /* سپی کردنی کۆنتڕۆڵەکان */
        opacity: 0.7;
    }
    </style>
    """, unsafe_allow_html=True)

# پیشاندانی لۆگۆ
if os.path.exists("logo.png"):
    with open("logo.png", "rb") as f:
        img_b64 = base64.b64encode(f.read()).decode()
        st.markdown(f'<div class="logo-container"><img src="data:image/png;base64,{img_b64}" class="logo-img"></div>', unsafe_allow_html=True)

st.markdown("<h1 class='title-text'>ARKAN.GRAPHIC</h1>", unsafe_allow_html=True)

# --- بەشی میوزیک (بە شێوازی ستاندارد کە لە مۆبایل باشتر کار دەکات) ---
music_file = "audio mp3.MP3"
if os.path.exists(music_file):
    with open(music_file, "rb") as f:
        m_data = f.read()
        m_b64 = base64.b64encode(m_data).decode()
        st.markdown(f"""
            <div style="text-align: center; margin-bottom: 20px;">
                <p style="font-size: 0.8rem; color: #00fff2; margin-bottom: 5px;">🎵 Play Background Music</p>
                <audio controls class="audio-player">
                    <source src="data:audio/mp3;base64,{m_b64}" type="audio/mp3">
                </audio>
            </div>
        """, unsafe_allow_html=True)

# دوگمەی لینکەکان
st.link_button("📸 Instagram", "https://www.instagram.com/arkan.graphicc/", use_container_width=True)
st.link_button("👻 Snapchat", "https://www.snapchat.com/add/arkan.graphic", use_container_width=True)
st.link_button("💬 Telegram Channel", "https://t.me/arkangraphic011", use_container_width=True)
st.link_button("🎵 TikTok Account", "https://www.tiktok.com/@arkan.graphic", use_container_width=True)

st.markdown("<br><p style='text-align: center; font-size: 0.7rem; color: #666;'>© 2026 ARKAN.GRAPHIC</p>", unsafe_allow_html=True)