import streamlit as st
import qrcode
from PIL import Image
import io

# 💖 Page setup
st.set_page_config(page_title="Cute QR Generator", page_icon="🌸")

# 🎨 Pink theme
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #ffc0cb, #ffe4e1);
}
h1 {
    color: #ff4d88;
    text-align: center;
    font-family: 'Comic Sans MS', cursive;
}
.stTextInput > div > div > input {
    border-radius: 10px;
    border: 2px solid #ff99cc;
    padding: 10px;
}
.stButton > button {
    background-color: #ff66b2;
    color: white;
    border-radius: 10px;
    padding: 10px 20px;
    font-size: 16px;
    border: none;
}
.stButton > button:hover {
    background-color: #ff3385;
}
</style>
""", unsafe_allow_html=True)

# 💕 Floating hearts background
st.markdown("""
<style>
.hearts {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;  /* so clicks still work */
    z-index: 9999;
}

.heart {
    position: absolute;
    bottom: -50px;
    font-size: 24px;
    animation: floatUp linear infinite;
    opacity: 0.6;
}

@keyframes floatUp {
    0% {
        transform: translateY(0);
        opacity: 1;
    }
    100% {
        transform: translateY(-110vh);
        opacity: 0;
    }
}
</style>

<div class="hearts">
    <div class="heart" style="left:5%; animation-duration:10s;">💖</div>
    <div class="heart" style="left:15%; animation-duration:12s;">💗</div>
    <div class="heart" style="left:25%; animation-duration:8s;">💘</div>
    <div class="heart" style="left:35%; animation-duration:11s;">💞</div>
    <div class="heart" style="left:45%; animation-duration:7s;">💕</div>
    <div class="heart" style="left:55%; animation-duration:13s;">💓</div>
    <div class="heart" style="left:65%; animation-duration:9s;">💝</div>
    <div class="heart" style="left:75%; animation-duration:14s;">💖</div>
    <div class="heart" style="left:85%; animation-duration:6s;">💗</div>
    <div class="heart" style="left:95%; animation-duration:10s;">💘</div>
</div>
""", unsafe_allow_html=True)

# 🌸 Title
st.title("🌸 Cute QR Code Generator 💖")

# 🎀 Input
data = st.text_input("Enter text or URL 💌")

# ✨ Generate QR
if st.button("Generate QR 🎀"):
    if data:
        qr = qrcode.make(data)

        buf = io.BytesIO()
        qr.save(buf, format="PNG")

        st.image(buf.getvalue(), caption="✨ Your Cute QR ✨")

        st.download_button("Download 💾", buf.getvalue(), "qr.png")

        st.success("Yayyy! QR Generated 💕")
    else:
        st.warning("Type something first 😤")