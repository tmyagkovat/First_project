#!/usr/bin/env python3
"""Game: Calculator."""
import random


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


def calculate_expression(expression):
    """Вычисляет математическое выражение."""
    if '+' in expression:
        a, b = expression.split(' + ')
        return int(a) + int(b)
    elif '-' in expression:
        a, b = expression.split(' - ')
        return int(a) - int(b)
    elif '*' in expression:
        a, b = expression.split(' * ')
        return int(a) * int(b)
    return None


def generate_math_question():
    """Генерирует случайное математическое выражение."""
    a = random.randint(1, 50)
    b = random.randint(1, 50)
    operation = random.choice(['+', '-', '*'])
    return f"{a} {operation} {b}"


def get_math_answer(question):
    """Возвращает правильный ответ на математический вопрос."""
    return calculate_expression(question)


def run_calc_game():
    """Запускает игру 'Калькулятор'."""
    description = 'What is the result of the expression?'
    run_game(description, generate_math_question, get_math_answer)


if __name__ == "__main__":
    run_calc_game()
