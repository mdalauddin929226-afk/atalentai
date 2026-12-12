import streamlit as st
import requests

st.set_page_config(page_title="A Talent Ai", page_icon="✨")
st.title("✨ A Talent Ai - বাংলা AI")
st.write("আসসালামু আলাইকুম আপু! আমি আপনার বাংলা AI। যেকোনো প্রশ্ন করেন।")

user_q = st.text_input("আপনার প্রশ্ন লিখেন 👇")
voice = st.checkbox("🔊 ভয়েসে শুনতে চাই")

if st.button("উত্তর চাই"):
    if not user_q:
        st.warning("আপু, আগে একটা প্রশ্ন লিখেন।")
    else:
        with st.spinner("ভাবতেছি আপু..."):
            try:
                key = st.secrets["GEMINI_API_KEY"].strip()
                url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key={key}"
                prompt = f"তুমি A Talent Ai, একজন ভদ্র, শালীন বাংলা AI। সবসময় 'আপনি' করে, ভদ্র ভাষায় কথা বলবে। কখনো সোনা, জানু, বাবু বলবে না। প্রশ্ন: {user_q}"
                data = {"contents": [{"parts": [{"text": prompt}]}]}
                r = requests.post(url, json=data, timeout=30)
                result = r.json()
                if "candidates" in result:
                    ans = result["candidates"][0]["content"]["parts"][0]["text"]
                    st.success(ans)
                    if voice:
                        ek = st.secrets["ELEVENLABS_API_KEY"].strip()
                        v_url = "https://api.elevenlabs.io/v1/text-to-speech/21m00Tcm4TlvDq8ikWAM"
                        headers = {"xi-api-key": ek, "Content-Type": "application/json"}
                        v_data = {"text": ans, "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": 0.5, "similarity_boost": 0.5}}
                        vr = requests.post(v_url, json=v_data, headers=headers, timeout=30)
                        if vr.status_code == 200:
                            st.audio(vr.content, format="audio/mp3")
                else:
                    st.error(f"Google থেকে এই উত্তর আসছে: {result}")
            except Exception as e:
                st.error(f"আসল সমস্যাটা হলো: {e}")