#!/usr/bin/env python3
"""Общий движок для всех игр."""


def run_game(game_description, generate_question, get_correct_answer):
    """
    Запускает игровой цикл.
    
    Args:
        game_description: Описание игры для пользователя
        generate_question: Функция генерации вопроса
        get_correct_answer: Функция получения правильного ответа
    """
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
