import time
import quiz_math

def play_round():
    calculator = quiz_math.random_calculate()
    question = quiz_math.get_question(calculator)
    answer = quiz_math.get_answer(calculator)
    print("What is the right answer?")
    time.sleep(0.8)
    print(f"\nRound: {question}\n")

    guess = input("Your answer ").strip()
    if guess.lower() == answer.lower():
        print("Its true")
        return True
    else:
        print(f"NO! The right answer is {answer}")
        return False

def main():
    print("Hello Welcome")
    score = 0
    rounds = 3
    for i in range(rounds):
        print(f"\nRound {i+1}/{rounds}\n")
        if play_round():
            score += 1
    print(f"The game has ended Ur {score}/{rounds}")

if __name__ == "__main__":
    main()
