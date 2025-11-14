#!/usr/bin/env python3
"""Game: Calculator."""
import random


def calculate_expression(expression):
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


def generate_question():
    a = random.randint(1, 50)
    b = random.randint(1, 50)
    operation = random.choice(['+', '-', '*'])
    return f"{a} {operation} {b}"


def get_correct_answer(question):
    return calculate_expression(question)


def run_calc_game():
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.dirname(__file__)))
    from engine import run_game
    
    description = 'What is the result of the expression?'
    run_game(description, generate_question, get_correct_answer)


if __name__ == "__main__":
    run_calc_game()
