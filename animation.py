# animation.py
# ==========================================
# This module provides simple text animations
# for the File Finder project.
# Used to make the app more interactive.
# ==========================================

import time


def loading_message(text: str = "Loading", dots: int = 3, delay: float = 0.5) -> None:
    """
    Show a loading animation with dots.
    :param text: shown before the dots
    :param dots: number of dots to show
    :param delay: delay between each dot
    :return: None
    """
    try:
        for i in range(dots):
            print(f"{text}{'.' * (i + 1)}", end="\r", flush=True)
            time.sleep(delay)
        print(" " * 20, end="\r")  # Clear line after animation
    except Exception as e:
        print(f"⚠️ Error showing loading animation: {e}")


def coffee_message() -> None:
    """
    Show a coffee-themed searching animation.
    :return: None
    """
    try:
        print("\n🔎 Searching your files... ☕ Do you want coffee while we look for it?")
        for i in range(4):
            print("Searching" + "." * (i + 1))
            time.sleep(0.7)
    except Exception as e:
        print(f"⚠️ Error showing coffee message: {e}")
