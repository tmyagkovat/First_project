#!/usr/bin/env python3
"""Game: Is number prime?"""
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


def is_prime(number):
    """Проверяет, является ли число простым."""
    if number < 2:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True


def generate_prime_question():
    """Генерирует случайное число."""
    return random.randint(1, 100)


def get_prime_answer(question):
    """Возвращает 'yes' если число простое, иначе 'no'."""
    number = int(question)
    return "yes" if is_prime(number) else "no"


def run_prime_game():
    """Запускает игру 'Простое ли число?'."""
    description = 'Answer "yes" if given number is prime. Otherwise answer "no".'
    run_game(description, generate_prime_question, get_prime_answer)


if __name__ == "__main__":
    run_prime_game()
