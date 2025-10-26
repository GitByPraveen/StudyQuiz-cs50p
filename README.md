# StudyQuiz - Test Your Score 🚀
### Here's Video Demo:  (https://youtu.be/8PerdzcoP5w)
#### Description:

Hello World, This is my final project for CS50P. I made a quiz app where you can upload your own questions and test yourself. It's simple - you make a JSON file with questions, upload it, answer them, and get your score.

I used Streamlit(it allow us to build web app in simple way,Kind Of Visual Appealing Interaction On Web) to make it look nice without dealing with HTML/CSS/JS all web technology.

## What's Inside The Project

### project.py
This is the main file that runs everything. When you start the app, it lets you upload a JSON file with your questions.

The functions I made:
- `loadingJsonFile()` - loads and validates the JSON file you upload
- `checkAnswer()` - compares your answer with the correct one
- `calculate_score()` - checks your answers and counts how many you got right
- `questions()` - get question from JsonFile with ("question","option") and show one by one using st.radio
- `clicked_buttonSample()` - toggles the example JSON display on/off
- `percentage()` - turns your score into a percentage
- `code_snippet()` - shows an example of how to format your JSON file

One last & imp function:

`quizTest()`- The `quizTest()` function opens a dialog box with all the questions. It shows them one by one with radio buttons so you can pick your answer. After you answer everything and hit submit, it calculates your score and shows you how you did.


I also used `st.session_state` a lot because Streamlit keeps rerunning the code, and I needed to remember like your score and whether you submitted the quiz or not by user.

There's a button that shows you an example JSON file format if you click it. This was helpful because I kept forgetting the exact format when making questions. The `code_snippet()` function displays a sample questions so you can copy the structure or follow structure.



### test_project.py
This file has all my tests. i Tested:
- `calculate_score()` - to make sure it counts right answers correctly,'score'.
- `percentage()` - to check the percentage math works
- `checkAnswer()` - to see if it matches answers properly

You can run `pytest` to check if everything works.
```
pytest test_project.py
```
### requirements.txt
Just two things needed:
- streamlit (for the web interface)
- pytest (for testing)

Run `pip install -r requirements.txt` to install them.

## To Run The Project PASTE Command In Terminal
(For Github Space)
```
streamlit run project.py
```
or (For Local)
```
python -m streamlit run project.py
```

## JSON File Format

Your questions need to look like this:

```json
[
  {
    "question": "What do bees produce?",
    "option": ["Milk", "Wax", "Honey", "Silk"],
    "answer": "Honey"
  },
  {
    "question": "Which is the fastest land animal?",
    "option": ["Lion", "Cheetah", "Tiger", "Leopard"],
    "answer": "Cheetah"
  }
]
```

Each question needs: the question text, a list of options, and the correct answer. The answer has to match one of the options exactly (it's case sensitive, so "Honey" is different from "honey").

**⚡ How It Work:**
- **Click Example Button** (optional) - If you want to see how JSON should look
- **Select The Json File** - Make Sure It's Structure Proper According To JsonFile Structure
- **Click -> Start Quiz** - After Selecting File It Will Show
- **Select Option** By Click The Option You Want
- **Submit The Answer**
- **Get Score**
- **Try Again** - Click to retake the quiz if you want

## Design Approach

**Why I Used Streamlit?** - I wanted a web interface but didn't know HTML/CSS, so Streamlit was perfect. You just write Python and it makes a website.

**Why JSON?** - It's easy to write and edit. Anyone can make a quiz without coding. Just copy the format and change the questions.It Also Helpful Me To Gets Hands On Json File Manipulation.

**Case Sensitive Answers** - I made it case sensitive because in real quizzes, spelling matters. If the answer is "Mars" and you write "mars", it counts as wrong.Well We Need To sure that json have that answer cause the user not type they select by clicking option

**Dialog Box for Quiz** - I used the dialog thing in Streamlit to keep the quiz separate. It looks cleaner and you won't accidentally close it while taking the quiz.

## Problems i Face

The hardest part was the session state stuff. Streamlit reruns your code every time you click something, so I had to use `st.session_state` to remember things like your score. It was confusing at first but I figured it out.

Another thing was the "Try Again" button. I had to reset all the session states properly so the quiz would restart fresh without any leftover data from the previous attempt.

## What I Learned

I learned how to make a web app with just Python, specially Streamlit which took me longer to get learn and implement. I also got better at structuring a project with multiple functions and tests. And I learned how to handle user input and make sure the app doesn't break when something goes wrong.

That's it !
