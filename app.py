import streamlit as st
import requests
st.set_page_config(page_title="A Talent Ai", page_icon="✨")
st.title("✨ A Talent Ai - বাংলা AI")
st.write("আসসালামু আলাইকুম আপু! লিখে, ছবি দিয়ে, বা ভয়েসে প্রশ্ন করেন।")
img = st.file_uploader("📷 ছবি পাঠাতে চাইলে এখানে চাপ দেন", type=["jpg", "png", "jpeg"])
if img:
    st.image(img, width=250)
    st.info("আপু, ছবি পাইছি! এখন নিচে লিখেন এই ছবিতে কি আছে?")
voice_msg = st.audio_input("🎤 ভয়েসে প্রশ্ন করতে চাইলে এখানে চাপ দেন")
if voice_msg:
    st.success("আপু, আপনার ভয়েস পাইছি!")
user_q = st.text_input("আপনার প্রশ্ন লিখেন 👇")
voice = st.checkbox("🔊 ভয়েসে শুনতে চাই")
if st.button("উত্তর চাই"):
    if not user_q and not voice_msg:
        st.warning("আপু, আগে একটা প্রশ্ন লিখেন বা ভয়েস দেন।")
    else:
        if not user_q:
            user_q = "আপু ভয়েসে প্রশ্ন করছে, তাকে ভদ্রভাবে বলেন ভয়েস শুনতে পাইছি, এখন লিখে প্রশ্ন করতে।"
        with st.spinner("ভাবতেছি আপু..."):
            try:
                key = st.secrets["GEMINI_API_KEY"].strip()
                url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key={key}"
                prompt = f"তুমি A Talent Ai, একজন ভদ্র, শালীন বাংলা AI। তুমি ভয়েসে কথা বলতে পারো, কারণ তোমার উত্তর ElevenLabs দিয়ে ভয়েস বানানো হবে। তাই কখনো বলবে না 'আমি ভয়েসে বলতে পারি না', 'আমি টেক্সট AI'। সবসময় 'আপনি' করে, ভদ্র ভাষায় কথা বলবে। কখনো সোনা, জানু, বাবু বলবে না। প্রশ্ন: {user_q}"
                data = {"contents": [{"parts": [{"text": prompt}]}]}
                r = requests.post(url, json=data, timeout=30)
                result = r.json()
                if "candidates" in result:
                    ans = result["candidates"][0]["content"]["parts