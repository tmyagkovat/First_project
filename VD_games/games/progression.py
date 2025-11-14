#!/usr/bin/env python3
"""Game: Arithmetic Progression."""
import random


def generate_progression():
    start = random.randint(1, 20)
    step = random.randint(1, 10)
    length = random.randint(5, 10)
    
    progression = []
    for i in range(length):
        progression.append(start + i * step)
    return progression


def generate_question():
    progression = generate_progression()
    hidden_index = random.randint(0, len(progression) - 1)
    
    progression_str = []
    for i, num in enumerate(progression):
        if i == hidden_index:
            progression_str.append("..")
        else:
            progression_str.append(str(num))
    
    return " ".join(progression_str)


def get_correct_answer(question):
    parts = question.split()
    hidden_index = parts.index("..")
    progression = []
    
    for part in parts:
        if part == "..":
            progression.append(None)
        else:
            progression.append(int(part))
    
    if hidden_index == 0:
        step = progression[2] - progression[1]
        return progression[1] - step
    elif hidden_index == len(progression) - 1:
        step = progression[1] - progression[0]
        return progression[-2] + step
    else:
        if hidden_index == 1:
            step = progression[3] - progression[2]
        else:
            step = progression[1] - progression[0]
        return progression[hidden_index - 1] + step


def run_progression_game():
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.dirname(__file__)))
    from engine import run_game
    
    description = 'What number is missing in the progression?'
    run_game(description, generate_question, get_correct_answer)


if __name__ == "__main__":
    run_progression_game()
