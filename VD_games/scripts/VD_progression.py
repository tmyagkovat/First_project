#!/usr/bin/env python3
"""Game: Arithmetic Progression."""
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


def generate_progression():
    """Генерирует арифметическую прогрессию."""
    start = random.randint(1, 20)
    step = random.randint(1, 10)
    length = random.randint(5, 10)
    
    progression = []
    for i in range(length):
        progression.append(start + i * step)
    
    return progression


def generate_question():
    """Генерирует вопрос с пропущенным числом в прогрессии."""
    progression = generate_progression()
    hidden_index = random.randint(0, len(progression) - 1)
    hidden_number = progression[hidden_index]
    
    # Создаем строку с пропущенным числом
    progression_str = []
    for i, num in enumerate(progression):
        if i == hidden_index:
            progression_str.append("..")
        else:
            progression_str.append(str(num))
    
    return " ".join(progression_str)


def get_correct_answer(question):
    """Вычисляет правильный ответ для прогрессии."""
    # Разбираем вопрос чтобы найти пропущенное число
    parts = question.split()
    
    # Находим индекс ".."
    hidden_index = parts.index("..")
    
    # Восстанавливаем прогрессию
    progression = []
    for part in parts:
        if part == "..":
            progression.append(None)
        else:
            progression.append(int(part))
    
    # Вычисляем шаг прогрессии
    if hidden_index == 0:
        # Пропущен первый элемент
        step = progression[2] - progression[1]
        return progression[1] - step
    elif hidden_index == len(progression) - 1:
        # Пропущен последний элемент
        step = progression[1] - progression[0]
        return progression[-2] + step
    else:
        # Пропущен элемент в середине
        if hidden_index == 1:
            step = progression[3] - progression[2]
        else:
            step = progression[1] - progression[0]
        return progression[hidden_index - 1] + step


def run_progression_game():
    """Запускает игру 'Арифметическая прогрессия'."""
    description = 'What number is missing in the progression?'
    run_game(description, generate_question, get_correct_answer)


if __name__ == "__main__":
    run_progression_game()
