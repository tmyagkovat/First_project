#!/usr/bin/env python3
"""Script for calculator game."""
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from games.calc import run_calc_game

if __name__ == "__main__":
    run_calc_game()
