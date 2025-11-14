#!/usr/bin/env python3
"""Game: Check if number is even."""
import random


def is_even(number):
    return number % 2 == 0


def generate_question():
    return str(random.randint(1, 100))


def get_correct_answer(question):
    number = int(question)
    return "yes" if is_even(number) else "no"


def run_even_game():
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.dirname(__file__)))
    from engine import run_game
    
    description = 'Answer "yes" if the number is even, otherwise answer "no".'
    run_game(description, generate_question, get_correct_answer)


if __name__ == "__main__":
    run_even_game()
