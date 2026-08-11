import google.generativeai as genai
import os
from dotenv import load_dotenv
import streamlit as st
load_dotenv()
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)
model=genai.GenerativeModel("gemini-2.5-flash")
def generate_question(topic):
    prompt=f"""
    you are a technical interviwer
    generate one interview question on {topic}
    Rules:
    -Medium difficulty
    -Clear question
    -No explanation
    """
    response=model.generate_content(prompt)
    return response.text
def evaluate_answer(
    question,
    answer
):

    prompt = f"""
    You are an expert interviewer.

    Question:
    {question}

    Candidate Answer:
    {answer}

    Evaluate the answer.

    Return:

    Score out of 10

    Strengths

    Weaknesses

    Correct Explanation
    """

    response = model.generate_content(
        prompt
    )

    return response.text
st.set_page_config(
    page_title="AI Mock Interviewer",
    page_icon="🎤"
)

st.title(
    "🎤 AI Mock Interviewer"
)

topic = st.selectbox(
    "Choose Topic",
    [
        "Java",
        "Python",
        "DSA",
        "Machine Learning",
        "DBMS"
    ]
)
if "question" not in st.session_state:
    st.session_state.question=""
if st.button("Start Interview"):
    with st.spinner("Generating Question"):
        st.session_state.question=(generate_question(topic))
if st.session_state.question:
    st.subheader("Interview question")
    st.write(st.session_state.question)
    answer=st.text_area("Your answer")
    if st.button("Submit answer"):
        if answer:
            with st.spinner("Evaluatiing..."):
                result=evaluate_answer(st.session_state.question,answer)
                st.subheader("Evaluation..")
                st.write(result)
    else:
        st.warning("please enter an answer")

