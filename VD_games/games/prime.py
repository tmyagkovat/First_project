#!/usr/bin/env python3
"""Game: Is number prime?"""
import random


def is_prime(number):
    if number < 2:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True


def generate_question():
    return str(random.randint(1, 100))


def get_correct_answer(question):
    number = int(question)
    return "yes" if is_prime(number) else "no"


def run_prime_game():
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.dirname(__file__)))
    from engine import run_game
    
    description = 'Answer "yes" if given number is prime. Otherwise answer "no".'
    run_game(description, generate_question, get_correct_answer)


if __name__ == "__main__":
    run_prime_game()
