# main.py
# ==========================================
# Main entry point for the File Finder app.
# It combines config, search, menus, and pagination.
# Includes complete error handling for safety.
# ==========================================

from config import init_config, update_root_path, toggle_case_sensitivity, update_display_size
from menu import show_menu
from search import search_files
from paginated_result import display_paginated_result
from animation import loading_message


def main() -> None:
    """
    Main function to run the File Finder application with error handling.
    :return: None
    """
    print("==========================================")
    print("      🗂️  FILE FINDER APPLICATION")
    print("==========================================")

    try:
        # Step 1 — Initialize configuration
        try:
            config = init_config()
        except Exception as E:
            print(f"⚠️ Error initializing configuration: {E}")
            config = {"root_path": ".", "case_sensitive": True, "display_size": 10}

        # Step 2 — Main Loop (runs until user exits)
        while True:
            try:
                print("\n==== MAIN MENU ====")
                main_choice = show_menu([
                    "Search for a File/Folder",
                    "View Current Settings",
                    "Edit Settings",
                    "Exit"
                ])

                # === Option 1: Search ===
                if main_choice == 1:
                    try:
                        query = input("Enter the file or folder name to search for: ").strip()
                        if not query:
                            print("⚠️ Please enter a valid search term.")
                            continue

                        results = search_files(config, query)
                        if len(results) > 0:
                            display_paginated_result(results, config)
                        else:
                            print("❌ No matching files or folders found.")
                    except KeyboardInterrupt:
                        print("\n⚠️ Search cancelled by user.")
                    except Exception as E:
                        print(f"⚠️ Error during search: {E}")

                # === Option 2: View Settings ===
                elif main_choice == 2:
                    try:
                        print("\nLoading your settings...")
                        loading_message("Fetching", 3, 0.4)
                        print("\n==== CURRENT SETTINGS ====")
                        for key, value in config.items():
                            print(f"{key}: {value}")
                    except Exception as E:
                        print(f"⚠️ Error displaying settings: {E}")

                # === Option 3: Edit Settings ===
                elif main_choice == 3:
                    try:
                        print("\nOpening settings menu...")
                        loading_message("Preparing", 3, 0.4)
                        edit_choice = show_menu([
                            "Change Root Path",
                            "Toggle Case Sensitivity",
                            "Change Display Size",
                            "Back to Main Menu"
                        ])

                        if edit_choice == 1:
                            try:
                                new_path = input("Enter new root path: ")
                                loading_message("Checking folder", 3, 0.5)
                                update_root_path(config, new_path)
                            except Exception as E:
                                print(f"⚠️ Error updating root path: {E}")

                        elif edit_choice == 2:
                            try:
                                loading_message("Applying", 3, 0.4)
                                toggle_case_sensitivity(config)
                            except Exception as E:
                                print(f"⚠️ Error toggling case sensitivity: {E}")

                        elif edit_choice == 3:
                            try:
                                new_size = int(input("Enter new display size (3–20): "))
                                loading_message("Saving", 3, 0.4)
                                update_display_size(config, new_size)
                            except ValueError:
                                print("⚠️ Please enter a valid number.")
                            except Exception as E:
                                print(f"⚠️ Error updating display size: {E}")

                        else:
                            loading_message("Returning", 3, 0.4)

                    except Exception as E:
                        print(f"⚠️ Error in settings menu: {E}")

                # === Option 4: Exit ===
                elif main_choice == 4:
                    try:
                        print("\nShutting down File Finder...")
                        loading_message("Shutting down", 4, 0.5)
                        print("\n👋 Exiting File Finder. Goodbye!")
                        break
                    except Exception as E:
                        print(f"⚠️ Error while closing app: {E}")
                        break

                # === Invalid Option ===
                else:
                    print("⚠️ Invalid option selected. Please try again.")

            except KeyboardInterrupt:
                print("\n⚠️ Operation interrupted by user. Returning to main menu...")
            except Exception as E:
                print(f"⚠️ Unexpected error in main loop: {E}")

    except KeyboardInterrupt:
        print("\n⚠️ Program manually stopped.")
    except Exception as E:
        print(f"⚠️ Fatal error: {E}")


# Run the app only if this file is executed directly
if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"⚠️ Critical application error: {e}")
