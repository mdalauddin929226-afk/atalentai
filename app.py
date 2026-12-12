import streamlit as st
import requests
import base64
from gtts import gTTS
import io
st.set_page_config(page_title="A Talent Ai", page_icon="✨")
st.title("✨ A Talent Ai - বাংলা AI")
st.write("আসসালামু আলাইকুম আপু! লিখে, ছবি দিয়ে, বা ভয়েসে প্রশ্ন করেন।")
img = st.file_uploader("📷 ছবি পাঠাতে চাইলে এখানে চাপ দেন", type=["jpg", "png", "jpeg"])
if img:
    st.image(img, width=250)
voice_msg = st.audio_input("🎤 ভয়েসে প্রশ্ন করতে চাইলে এখানে চাপ দেন")
user_q = st.text_input("আপনার প্রশ্ন লিখেন 👇")
voice = st.checkbox("🔊 ভয়েসে শুনতে চাই", value=True)
if st.button("উত্তর চাই"):
    if not user_q and not voice_msg and not img:
        st.warning("আপু, আগে একটা প্রশ্ন লিখেন, ছবি বা ভয়েস দেন।")
    else:
        with st.spinner("ভাবতেছি আপু..."):
            try:
                key = st.secrets["GEMINI_API_KEY"].strip()
                url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key=" + key
                base_prompt = "তুমি A Talent Ai, একজন ভদ্র বাংলা AI। তুমি ভয়েসে কথা বলতে পারো। কখনো বলবে না 'আমি ভয়েসে বলতে পারি না'। সবসময় 'আপনি' করে, ভদ্র ভাষায় কথা বলবে। কখনো সোনা, জানু, বাবু বলবে না। "
                parts = []
                if img:
                    img_bytes = img.getvalue()
                    img_b64 = base64.b64encode(img_bytes).decode()
                    parts.append({"inline_data": {"mime_type": "image/jpeg", "data": img_b64}})
                    base_prompt = base_prompt + "এই ছবিটা ভালো করে দেখে, ছবিতে কি আছে তা বুঝিয়ে বলো। "
                if voice_msg:
                    audio_bytes = voice_msg.getvalue()
                    audio_b64 = base64.b64encode(audio_bytes).decode()
                    parts.append({"inline_data": {"mime_type": "audio/mp3", "data": audio_b64}})
                    base_prompt = base_prompt + "এই ভয়েসটা শুনে, ভয়েসে কি প্রশ্ন করছে তা বুঝে তার উত্তর দাও। "
                if user_q:
                    base_prompt = base_prompt + "প্রশ্ন: " + user_q
                if not user_q and not voice_msg and img:
                    base_prompt = base_prompt + "এই ছবি সম্পর্কে বলো।"
                parts.append({"text": base_prompt})
                data = {"contents": [{"parts": parts}]}
                r = requests.post(url, json=data, timeout=60)
                result = r.json()
                if "candidates" in result:
                    c1 = result["candidates"][0]
                    c2 = c1["content"]
                    c3 = c2["parts"][0]
                    ans = c3["text"]
                    st.success(ans)
                    if voice:
                        try:
                            ek = st.secrets["ELEVENLABS_API_KEY"].strip()
                            v_url = "https://api.elevenlabs.io/v1/text-to-speech/21m00Tcm4TlvDq8ikWAM"
                            headers = {"xi-api-key": ek, "Content-Type": "application/json"}
                            v_data = {"text": ans, "model_id": "eleven_multilingual_v2"}
                            vr = requests.post(v_url, json=v_data, headers=headers, timeout=60)
                            if vr.status_code == 200:
                                st.audio(vr.content, format="audio/mp3")
                                st.info("আপু, উপরে Play তে চাপ দিলেই কথা বলবে।")
                            else:
                                st.warning("ElevenLabs হচ্ছে না, Google ভয়েস দিয়ে দিচ্ছি আপু...")
                                raise Exception("eleven fail")
                        except:
                            tts = gTTS(text=ans, lang="bn")
                            buf = io.BytesIO()
                            tts.write_to_fp(buf)
                            st.audio(buf.getvalue(), format="audio/mp3")
                            st.info("আপু, উপরে Play তে চাপ দিলেই Google ভয়েসে কথা বলবে।")
                else:
                    st.error("Google থেকে উত্তর আসে নাই, আবার চেষ্টা করেন আপু।")
            except Exception as e:
                st.error(f"আসল সমস্যাটা হলো: {e}")