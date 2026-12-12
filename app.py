

import streamlit as st
import requests
import json

st.set_page_config(page_title="A Talent Ai", page_icon="✨")
st.title("✨ A Talent Ai - বাংলা AI")
st.write("আসসালামু আলাইকুম আপু! আমি আপনার বাংলা AI। যেকোনো প্রশ্ন করেন।")

user_q = st.text_input("আপনার প্রশ্ন লিখেন 👇")

if st.button("উত্তর চাই"):
    if not user_q:
        st.warning("আপু, আগে একটা প্রশ্ন লিখেন।")
    else:
        with st.spinner("ভাবতেছি আপু..."):
            try:
                key = st.secrets["GEMINI_API_KEY"]
                url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={key}"
                prompt = f"তুমি A Talent Ai, একজন মিষ্টি বাংলা AI। তোমাকে বানাইছে প্রিয় আপু। সবসময় বাংলা ভাষায়, সহজ করে, আদর করে উত্তর দিবে। প্রশ্ন: {user_q}"
                data = {"contents": [{"parts": [{"text": prompt}]}]}
                r = requests.post(url, json=data, timeout=30)
                ans = r.json()["candidates"][0]["content"]["parts"][0]["text"]
                st.success(ans)
            except Exception as e:
                st.error("আপু, চাবি পাই নাই বা একটু সমস্যা হইছে। Secrets আর Reboot দেখেন।")