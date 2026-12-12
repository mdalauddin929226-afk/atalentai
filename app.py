import streamlit as st
import requests

st.set_page_config(page_title="A Talent Ai", page_icon="✨")
st.title("✨ A Talent Ai - বাংলা AI")
st.write("আসসালামু আলাইকুম আপু! লিখে, ছবি দিয়ে, বা ভয়েসে প্রশ্ন করেন।")

# ১. ছবি পাঠানোর বাটন
img = st.file_uploader("📷 ছবি পাঠাতে চাইলে এখানে চাপ দেন", type=["jpg", "png", "jpeg"])
if img:
    st.image(img, width=250)
    st.info("আপু, ছবি পাইছি! এখন নিচে লিখেন এই ছবিতে কি আছে?")

# ২. ভয়েস পাঠানোর বাটন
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
                            st.info("আপু, উপরে ▶️ Play তে চাপ দিলেই কথা বলবে।")
                        else:
                            st.warning(f"ভয়েস আসে নাই আপু, ElevenLabs বলছে: {vr.text[:200]}")
                else:
                    st.error(f"Google থেকে এই উত্তর আসছে: {result}")
            except Exception as e:
                st.error(f"আসল সমস্যাটা হলো: {e}")