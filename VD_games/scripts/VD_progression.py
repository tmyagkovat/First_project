#!/usr/bin/env python3
"""Script for progression game."""
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from games.progression import run_progression_game

if __name__ == "__main__":
    run_progression_game()
