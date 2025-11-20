import random

calculation = [
    {"answer": "12", "calculation": "9+3"},
    {"answer": "17", "calculation": "12+5"},
    {"answer": "45", "calculation": "40+5"},
    {"answer": "15", "calculation": "30/2"}
]

def random_calculate():
    return random.choice(calculation)

def get_question(calculate):
    return calculate["calculation"]

def get_answer(calculate):
    return calculate["answer"]
