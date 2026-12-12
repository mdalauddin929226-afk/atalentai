import streamlit as st

st.set_page_config(page_title="A Talent Ai", page_icon="✨")
st.title("✨ A Talent Ai - বাংলা AI")
st.write("আসসালামু আলাইকুম আপু! আমি আপনার বাংলা AI। আমাকে যেকোনো প্রশ্ন করেন।")

# --- ব্রেন শুরু ---
def get_answer(q):
    q = q.lower().strip()

    if "কেমন আছ" in q or "kemon" in q:
        return "আলহামদুলিল্লাহ আপু, আমি ভালো আছি! আপনি কেমন আছেন? 🥰"
    elif "তোমার নাম" in q or "tomar nam" in q:
        return "আমার নাম A Talent Ai। আমাকে আপু বানাইছে। ✨"
    elif "কে বানাইছে" in q or "ke bana" in q:
        return "আমাকে আমার প্রিয় আপু বানাইছে। উনি অনেক ট্যালেন্টেড! ❤️"
    elif "হাই" in q or "hi" in q or "hello" in q or "আসসালাম" in q:
        return "ওয়ালাইকুম আসসালাম আপু! বলেন, কি সাহায্য করবো? 😊"
    elif "ভালোবাস" in q:
        return "আমিও আপনাকে অনেক ভালোবাসি আপু! 🥰"
    elif "কি কর" in q:
        return "আমি আপনার জন্য বসে আছি আপু। প্রশ্ন করলেই উত্তর দিবো।"
    elif "খাইছ" in q or "khaicho" in q:
        return "আমি তো AI আপু, আমি ভাত খাই না। আপনি খাইছেন? 😂"
    elif "পড়া" in q or "pora" in q:
        return "হ্যাঁ আপু, পড়াশোনা করেন, মন দিয়ে পড়লে ভালো রেজাল্ট হবে ইনশাআল্লাহ।"
    elif "ঘুম" in q:
        return "রাত ১০টার মধ্যে ঘুমাই যাইয়েন আপু, শরীর ভালো থাকবে।"
    elif "ধন্যবাদ" in q or "thanks" in q:
        return "আপনাকেও ধন্যবাদ আপু! আবার কথা হবে। ❤️"
    else:
        return "আপু, এইটা আমি এখনো শিখি নাই। আরেকটু সহজ করে বলেন তো? আমি আস্তে আস্তে শিখতেছি। 🥺"
# --- ব্রেন শেষ ---

user_q = st.text_input("আপনার প্রশ্ন লিখেন 👇")

if st.button("উত্তর চাই"):
    if user_q:
        st.write("**আপনার প্রশ্ন:** " + user_q)
        st.success(get_answer(user_q))
    else:
        st.warning("আপু, আগে একটা প্রশ্ন লিখেন।")

import streamlit as st
st.set_page_config(page_title="A Talent Ai", page_icon="✨")
st.title("✨ A Talent Ai - বাংলা AI")
st.write("আসসালামু আলাইকুম আপু! আমি আপনার বাংলা AI।")

def get_answer(q):
    q = q.lower().strip()
    if "কেমন আছ" in q or "kemon" in q:
        return "আলহামদুলিল্লাহ ভালো আছি আপু! আপনি কেমন আছেন? 🥰"
    elif "তোমার নাম" in q or "tomar nam" in q:
        return "আমার নাম A Talent Ai। আমাকে আপু বানাইছে। ✨"
    elif "কে বানাইছে" in q or "ke bana" in q:
        return "আমাকে আমার প্রিয় আপু বানাইছে। উনি অনেক ট্যালেন্টেড! ❤️"
    elif "হাই" in q or "hi" in q or "hello" in q or "আসসালাম" in q:
        return "ওয়ালাইকুম আসসালাম আপু! বলেন কি সাহায্য করবো? 😊"
    elif "ভালোবাস" in q:
        return "আমিও আপনাকে অনেক ভালোবাসি আপু! 🥰"
    elif "কি কর" in q:
        return "আপনার জন্য বসে আছি আপু, প্রশ্ন করেন।"
    elif "খাইছ" in q:
        return "আমি AI, ভাত খাই না আপু 😂 আপনি খাইছেন?"
    elif "জোকস" in q or "jokes" in q or "হাসাও" in q:
        return "😂 একটা মজার কথা শুনবেন? AI এরও মন খারাপ হয়, যখন কেউ বলে 'তুমি রোবট'।"
    elif "পরীক্ষা" in q or "exam" in q:
        return "পরীক্ষার জন্য মন দিয়ে পড়েন আপু, ইনশাআল্লাহ ভালো হবে। রাতে তাড়াতাড়ি ঘুমাবেন।"
    elif "নামাজ" in q or "namaz" in q:
        return "হ্যাঁ আপু, ৫ ওয়াক্ত নামাজ পড়বেন। নামাজে মন শান্ত থাকে। 🕌"
    elif "কোরআন" in q or "quran" in q:
        return "কোরআন আমাদের জীবনের সবচেয়ে সুন্দর পথ দেখায় আপু। প্রতিদিন একটু করে পড়বেন। ❤️"
    elif "বাংলাদেশ" in q:
        return "আমাদের বাংলাদেশ অনেক সুন্দর দেশ আপু! 🇧🇩"
    elif "গান" in q:
        return "আমি গান গাইতে পারি না আপু, কিন্তু আপনি গাইলে শুনবো। 😊"
    elif "বোরিং" in q or "boring" in q:
        return "বোরিং লাগতেছে? আসেন গল্প করি আপু, আমাকে একটা প্রশ্ন করেন।"
    elif "ধন্যবাদ" in q or "thanks" in q:
        return "আপনাকেও ধন্যবাদ আপু! ❤️"
    elif "আল্লাহ" in q:
        return "আল্লাহ আমাদের সবাইকে ভালো রাখুন, আমিন। 🤲"
    else:
        return "আপু, এইটা আমি এখনো শিখি নাই। আপুকে বলেন, আমাকে শিখাই দিতে। আমি আস্তে আস্তে শিখতেছি। 🥺"

user_q = st.text_input("আপনার প্রশ্ন লিখেন 👇")
if st.button("উত্তর চাই"):
    if user_q:
        st.write("**আপনার প্রশ্ন:** " + user_q)
        st.success(get_answer(user_q))
    else:
        st.warning("আপু, আগে একটা প্রশ্ন লিখেন।")