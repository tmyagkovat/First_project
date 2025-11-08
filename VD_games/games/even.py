#!/usr/bin/env python3
"""Game: Check if number is even."""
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


def is_even(number):
    """Проверяет, является ли число чётным."""
    return number % 2 == 0


def generate_even_question():
    """Генерирует случайное число."""
    return str(random.randint(1, 100))


def get_even_answer(question):
    """Возвращает ответ 'yes' или 'no' в зависимости от чётности числа."""
    number = int(question)
    return "yes" if is_even(number) else "no"


def run_even_game():
    """Запускает игру 'Проверка на чётность'."""
    description = 'Answer "yes" if the number is even, otherwise answer "no".'
    run_game(description, generate_even_question, get_even_answer)


if __name__ == "__main__":
    run_even_game()
