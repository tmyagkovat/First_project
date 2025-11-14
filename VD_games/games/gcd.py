#!/usr/bin/env python3
"""Game: Greatest Common Divisor."""
import random
import math


def generate_question():
    a = random.randint(1, 100)
    b = random.randint(1, 100)
    return f"{a} {b}"


def get_correct_answer(question):
    a, b = map(int, question.split())
    return math.gcd(a, b)


def run_gcd_game():
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.dirname(__file__)))
    from engine import run_game
    
    description = 'Find the greatest common divisor of given numbers.'
    run_game(description, generate_question, get_correct_answer)


if __name__ == "__main__":
    run_gcd_game()
