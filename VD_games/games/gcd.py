#!/usr/bin/env python3
"""Game: Greatest Common Divisor."""
import random
import math


def run_game(game_description, generate_question, get_correct_answer):
    """Общий игровой движок."""
    print("Welcome to the VD Games!")
    
    name = input("May I have your name? ").strip()
    print(f"Hello, {name}!")
    
    print(game_description)
    
    correct_answers_count = 0
    needed_correct = 3
    
    while correct_answers_count < needed_correct:
        question = generate_question()
        print(f"Question: {question}")
        
        user_answer = input("Your answer: ").strip()
        correct_answer = get_correct_answer(question)
        
        if user_answer == str(correct_answer):
            print("Correct!")
            correct_answers_count += 1
        else:
            msg = f"'{user_answer}' is wrong answer ;(. Correct answer was '{correct_answer}'."
            print(msg)
            print(f"Let's try again, {name}!")
            return
    
    print(f"Congratulations, {name}!")


def generate_gcd_question():
    """Генерирует два случайных числа для нахождения НОД."""
    a = random.randint(1, 100)
    b = random.randint(1, 100)
    return f"{a} {b}"


def get_gcd_answer(question):
    """Вычисляет НОД двух чисел."""
    a, b = map(int, question.split())
    return math.gcd(a, b)


def run_gcd_game():
    """Запускает игру 'Наибольший общий делитель'."""
    description = 'Find the greatest common divisor of given numbers.'
    run_game(description, generate_gcd_question, get_gcd_answer)


if __name__ == "__main__":
    run_gcd_game()
