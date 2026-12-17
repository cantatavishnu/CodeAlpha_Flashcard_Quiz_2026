import streamlit as st

st.set_page_config(page_title="Flashcard Quiz App", page_icon="📚")

flashcards = [
    {"question": "What is Python?", "answer": "Python is a high-level programming language."},
    {"question": "What is a variable?", "answer": "A variable stores data in a program."},
    {"question": "What is a list in Python?", "answer": "A list stores multiple items in one variable."},
    {"question": "What is a function?", "answer": "A function is a reusable block of code."},
    {"question": "What is a loop?", "answer": "A loop repeats a block of code."}
]

if "current_card" not in st.session_state:
    st.session_state.current_card = 0
if "show_answer" not in st.session_state:
    st.session_state.show_answer = False

st.title("📚 Flashcard Quiz App")
st.write("Learn and test your knowledge!")

total = len(flashcards)
index = st.session_state.current_card
card = flashcards[index]

st.progress((index + 1) / total)
st.write(f"Card {index + 1} of {total}")
st.subheader("Question")
st.info(card["question"])

if st.button("Show Answer"):
    st.session_state.show_answer = True

if st.session_state.show_answer:
    st.subheader("Answer")
    st.success(card["answer"])

col1, col2 = st.columns(2)
with col1:
    if st.button("⬅ Previous"):
        st.session_state.current_card = max(0, index - 1)
        st.session_state.show_answer = False
        st.rerun()
with col2:
    if st.button("Next ➡"):
        st.session_state.current_card = min(total - 1, index + 1)
        st.session_state.show_answer = False
        st.rerun()

if st.button("Restart Quiz"):
    st.session_state.current_card = 0
    st.session_state.show_answer = False
    st.rerun()
