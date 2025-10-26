import pytest
import json
import streamlit as st
from project import calculate_score,percentage,checkAnswer

#For Testing Purpose
sampleJson = [{
    "question": "What do bees produce?",
    "option": ["Milk", "Wax", "Honey", "Silk"],
    "answer": "Honey"
  },
  {
    "question": "Which is the fastest land animal?",
    "option": ["Lion", "Cheetah", "Tiger", "Leopard"],
    "answer": "Cheetah"
  }]

#calculate_score
def test_calculate_score():

    uAnswer = ["Wax","Cheetah"]
    assert calculate_score(uAnswer,sampleJson) == 1

    uAnswer = ["Wax","Tiger"]
    assert calculate_score(uAnswer,sampleJson) == 0

    uAnswer = ["Honey","Cheetah"]
    assert calculate_score(uAnswer,sampleJson) == 2

    with pytest.raises(TypeError):
        calculate_score()


#percentage
def test_percentage():
    assert percentage(1,1) == "100.00%"
    assert percentage(0,1) == "0.00%"
    assert percentage(1,0) == "0.00%"

#checkAnswer
def test_checkAnswer():
    assert checkAnswer("Sunny","sunny") == False
    assert checkAnswer("Sunny","Sunny") == 1
