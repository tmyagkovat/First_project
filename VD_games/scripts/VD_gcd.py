#!/usr/bin/env python3
"""Script for GCD game."""
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from games.gcd import run_gcd_game

if __name__ == "__main__":
    run_gcd_game()
