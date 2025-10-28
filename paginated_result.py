#===== Notes ======#
# This module contains helper utilities like
# paginated display for search results.

def display_paginated_result(results: list[dict[str, object]], config: dict[str, int | object]) -> None:
    """
    Displays search results one page at a time and keeps track of the current page.
    :param results: List of result dictionaries.
    :param config: The app's configuration dictionary containing 'display_size'
    :return: None
    """

    try:
        total_search: int = len(results)
        if total_search == 0:
            print("No results to display.")
            return

        # Display size per page
        display_size: int = config.get("display_size", 10)

        # Track the user's current page (use from config or start fresh)
        current_page: int = config.get("current_page", 0)

        while True:
            # Calculate page boundaries
            start_page: int = current_page * display_size
            end_page: int = min(start_page + display_size, total_search)

            # Extract the results for this page
            page_results: list[dict[str, object]] = results[start_page:end_page]

            # Display page header
            print("\n==============================")
            total_pages = (total_search + display_size - 1) // display_size
            print(f"📄 Showing Page {current_page + 1} of {total_pages}")
            print("==============================")

            # Display results for this page
            for i, item in enumerate(page_results, start=start_page + 1):
                print(f"{i}. {item['path']}")
                print(f"   Directory: {item['is_directory']}")
                print(f"   Created:   {item['created']}")
                print(f"   Modified:  {item['modified']}")
                print("-" * 50)

            # Navigation options
            print("\nOptions:")
            if end_page < total_search:
                print("N - Next Page")
            if current_page > 0:
                print("P - Previous Page")
            print("M - Return to Main Menu")

            # Get user input
            choice: str = input("\nEnter choice: ").strip().upper()

            if choice == "N" and end_page < total_search:
                current_page += 1
                config["current_page"] = current_page  # Save progress
            elif choice == "P" and current_page > 0:
                current_page -= 1
                config["current_page"] = current_page  # Save progress
            elif choice == "M":
                config["current_page"] = 0  # Reset when returning to menu
                break
            else:
                print("⚠️ Invalid choice. Please try again.")

    except Exception as e:
        print(f"⚠️ Error displaying results: {e}")
