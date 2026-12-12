

import streamlit as st
import requests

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
                key = st.secrets["GEMINI_API_KEY"].strip()
                # নতুন মডেল ব্যবহার করলাম
                url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key={key}"
                prompt = f"তুমি A Talent Ai, একজন ভদ্র, শালীন বাংলা AI। সবসময় 'আপনি' করে, ভদ্র ভাষায়, সম্মান দিয়ে কথা বলবে। কখনো সোনা, জানু, বাবু, মিষ্টি এইসব আদুরে শব্দ ব্যবহার করবে না। তুমি একজন শিক্ষিকা / বড় আপুর মতো ভদ্রভাবে বুঝিয়ে দিবে। সবসময় বাংলা ভাষায়, সহজ করে। যেমন প্রশ্ন করবে তেমন ভদ্র ভাবে উত্তর দিবা প্রশ্ন: {user_q}"
                data = {"contents": [{"parts": [{"text": prompt}]}]}
                r = requests.post(url, json=data, timeout=30)
                result = r.json()
                if "candidates" in result:
                    ans = result["candidates"][0]["content"]["parts"][0]["text"]
                    st.success(ans)
                else:
                    st.error(f"Google থেকে এই উত্তর আসছে: {result}")
            except Exception as e:
                st.error(f"আসল সমস্যাটা হলো: {e}")