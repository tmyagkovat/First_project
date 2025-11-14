#!/usr/bin/env python3
"""Script for even game."""
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from games.even import run_even_game

if __name__ == "__main__":
    run_even_game()
