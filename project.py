#✅ ❌ 👉 🧠 💯 ⚠
import json
import streamlit as st
# st.session_state

if "clickSampleJson" not in st.session_state:
    st.session_state.clickSampleJson = False

if 'submitted' not in st.session_state:
    st.session_state.submitted = False

if 'startbtn' not in st.session_state:
    st.session_state.startbtn = False

if "score" not in st.session_state:
    st.session_state.score = 0
if "tryagain" not in st.session_state:
    st.session_state.tryagain = 0

#checkjson File
def loadingJsonFile(checkjson):
    try:
        correct_data = json.load(checkjson)
        return correct_data
    except:
        st.warning("⚠Not Valid File")

#check User Answer Is Same As Correct Answer
def checkAnswer(userAnswer,correctAnswer):
    if userAnswer == correctAnswer:
        return True
    else:
        return False

#score of each question 0 or 1
def calculate_score(userAnswerlist,data):
    score=0
    for correct_answer in data:
        for each_Answer in userAnswerlist:
            if checkAnswer(each_Answer,correct_answer['answer']):
                score+=1
    return score

def questions(index,questions):

    st.title(f"{questions['question']}")
    # answer = questions['answer']
    userAnswer = st.radio(f"select option:👇",
                          [option for option in questions['option']])
    return (userAnswer)

#--Dialog---
@st.dialog("Test Your Score🧠 ",dismissible=False,width="medium")
def quizTest(data):

    list = []
    for i,q in enumerate(data):
        userAnswer = questions(i,q)
        list.append(userAnswer)
    left, SubmitBtn,right = st.columns(3, vertical_alignment="bottom")
    # st.write(list)
    if SubmitBtn.button(f"✅ :green[Submit]"):
        score = calculate_score(list,data)
        st.session_state.score = score
        st.session_state.submitted = True
        st.session_state.startbtn = False
        st.rerun()



#Json Sample Code
def clicked_buttonSample():
    st.session_state.clickSampleJson = (st.session_state.clickSampleJson == False)

#function:get_percentage
def percentage(score,totalQuestion):
    if totalQuestion == 0:
        return "0.00%"
    return f"{score/totalQuestion*100:.2f}%"

def main():

    #Title
    st.title("_Welcome_ To :green[Study Quiz!]📚 ")


    #-----------------------
    #[Open]Sample Json Code
    #-----------------------
    st.button("💡:blue-background[Example] **Json File**",on_click=clicked_buttonSample)

    if st.session_state.clickSampleJson:
        st.header(f":blue[Json File] Formatted!",divider=True)
        code_snippet()
    #-----------------------
    #[closed]Json Sample Code
    #-----------------------


    ##
    uploadedfile = st.file_uploader("Select Question Json File",  type="json")

    col1, startTest , col3 = st.columns(3)

    ##
    if uploadedfile is not None:
        data = loadingJsonFile(uploadedfile)

        if not st.session_state.submitted and not st.session_state.startbtn:
            if startTest.button("👉 _Start Your Quiz_ "):
                st.session_state.startbtn = True
                quizTest(data)
        elif not st.session_state.submitted and st.session_state.startbtn:
            quizTest(data)

        if st.session_state.submitted:
            score = st.session_state.score
            st.title(f"▶Your Score : :green[{score}] ")
            st.write(f":blue[_out of {len(data)}_]")
            st.header(f"Percentage : :orange[{percentage(score, len(data))}] ", divider=True)
            if score == len(data):
                st.success("**Great! You Score 💯**")
            if score == 0:
                st.error("**Oops! You didn't Score Well**")
            if st.button("🔄Try Again"):
                st.session_state.tryagain
                st.session_state.submitted =False
                st.session_state.score = False
                st.session_state.startbtn = False
                st.rerun()



#-----------------------
#Json Sample Code
#-----------------------
def code_snippet():
    #code snippet
    code = '''[
{
    "question": "Which planet is known as the Red Planet?",
    "option": ["Earth", "Mars", "Jupiter", "Venus"],
    "answer": "Mars"
},
{
    "question": "How many continents are there on Earth?",
    "option": ["5", "6", "7", "8"],
    "answer": "7"
}
]'''
    st.code(code, language="json")




if __name__ == "__main__":
    main()



