import streamlit as st
from api_calling import note_generator,question_ans

st.set_page_config(
    page_title="AI Study Routine Generator",
    page_icon="📚"
)

st.title("📚 Welcome! I am your AI Support")
st.markdown("I am here to help you create a study routine.")
st.divider()

selected_option = st.selectbox(
    "What do you want from me?",
    ("Study Routine","Question"),
    index=None,
    placeholder="Select your choice"
)

if selected_option == "Study Routine":

    cls = st.selectbox(
        "In which class do you read?",
        ["Class 12", "Class 11", "Class 10", "Class 9", "Class 8"],
        index=None,
        placeholder="Select your class"
    )

    group = st.selectbox(
        "In which group do you study?",
        ["Science", "Humanities", "Commerce"],
        index=None,
        placeholder="Select your group"
    )

    hours = st.number_input(
        "How many hours can you study per day?",
        min_value=1,
        max_value=16,
        value=None
    )

    if st.button("Generate Study Routine"):

        with st.spinner("Generating your study routine..."):

            routine = note_generator(
                cls=cls,
                group=group,
                hours=hours
            )

        st.subheader("📅 Your Study Routine: ")
        st.write(routine)

if selected_option == "Question":
    cls = st.selectbox(
        "In which class do you read?",
        ["Class 12", "Class 11", "Class 10", "Class 9", "Class 8"],
        index=None,
        placeholder="Select your class"
    )

    group = st.selectbox(
        "In which group do you study?",
        ["Science", "Humanities", "Commerce"],
        index=None,
        placeholder="Select your group"
    )

    question = st.text_input(
        "write your question",
        placeholder="write your question here..."
    )

    if st.button("Generate Your Question Answer"):

        with st.spinner("Generating your question answer..."):

            ans = question_ans(
                cls=cls,
                group=group,
                question=question
            )

        st.subheader("#Your Question answer: ")
        st.write(ans)