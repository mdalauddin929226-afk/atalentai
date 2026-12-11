import streamlit as st

st.set_page_config(page_title="A Talent Ai", page_icon="✨")
st.title("✨ A Talent Ai - বাংলা AI")
st.write("আসসালামু আলাইকুম আপু! আমি আপনার বাংলা AI। আমাকে যেকোনো প্রশ্ন করেন।")

q = st.text_input("আপনার প্রশ্ন লিখেন:")
if st.button("উত্তর চাই"):
    if q:
        st.success(f"আপনার প্রশ্ন: {q}")
        st.write("এইটা A Talent Ai এর প্রথম ভার্সন। খুব তাড়াতাড়ি আমি আরো স্মার্ট হবো ইনশাআল্লাহ!")
    else:
        st.warning("আগে একটা প্রশ্ন লিখেন আপু।")
