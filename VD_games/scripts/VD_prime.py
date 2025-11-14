#!/usr/bin/env python3
"""Script for prime game."""
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from games.prime import run_prime_game

if __name__ == "__main__":
    run_prime_game()
