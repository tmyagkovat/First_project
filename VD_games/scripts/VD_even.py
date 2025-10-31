#!/usr/bin/env python3
"""Game: Check if number is even."""
import random


def is_even(number):
    """Check if number is even."""
    return number % 2 == 0


def run_even_game():
    """Run the even number game."""
    print("Welcome to the VD Games!")
    
    name = input("May I have your name? ").strip()
    print(f"Hello, {name}!")
    
    print('Answer "yes" if the number is even, otherwise answer "no".')
    
    correct_count = 0
    needed_correct = 3
    
    while correct_count < needed_correct:
        number = random.randint(1, 100)
        print(f"Question: {number}")
        
        user_answer = input("Your answer: ").strip().lower()
        correct_answer = "yes" if is_even(number) else "no"
        
        if user_answer == correct_answer:
            print("Correct!")
            correct_count += 1
        else:
            msg = f"'{user_answer}' is wrong answer ;(. Correct answer was '{correct_answer}'."
            print(msg)
            print(f"Let's try again, {name}!")
            return
    
    print(f"Congratulations, {name}!")


if __name__ == "__main__":
    run_even_game()
