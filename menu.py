# menus.py
# ==========================================
# This module provides helper functions for
# displaying menus and handling user input.
# ==========================================

def show_menu(options: list[str]) -> int:
    """
    Display a menu of options and return the user's valid choice.
    Keeps asking until a valid number is entered.
    :param options: List of strings representing the menu options.
    :return: int: The index of the user's chosen option
    """
    try:
        while True:
            print("\nPlease choose an option:")
            for i, option in enumerate(options, start=1):
                print(f"{i}. {option}")

            try:
                choice = int(input("Enter your choice: ")) # input function
                if 1 <= choice <= len(options):
                    return choice
                else:
                    print("❌ Invalid number. Try again.")
            except ValueError:
                print("⚠️ Please enter a valid number.")
            except Exception as e:
                print(f"⚠️ Unexpected input error: {e}")
    except Exception as e:
        print(f"⚠️ Error displaying menu: {e}")
        return 0  # Safe fallback in case of any critical error

