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