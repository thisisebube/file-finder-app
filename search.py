#===== Notes =====#
# This module handles searching for files and
# folders in the specified root directory.
# It uses configuration settings such as
# case sensitivity and root path.

import os
import time
from datetime import datetime
from pathlib import Path
from animation import coffee_message

def search_files(config: dict[str, object], query: str) -> list[dict[str, object]]:
    """
    Search for files and folders that match a user-provided query.
    :param config: The app's configuration dictionary containing search settings
    :param query: The search term entered by the user.
    :return: a list of dictionaries, each containing details about a matching file
    """

    try:
        # Extract settings from the configuration dictionary
        root = str(config["root_path"])
        case_sensitive = config["case_sensitive"]

        # Convert query to lowercase if the search is not case-sensitive
        query_to_match = query if case_sensitive else query.lower()

        # This list will store all matching items
        results: list[dict[str, object]] = []

        # === Simple fun message before searching ===
        coffee_message()

        # Record the start time to measure how long the search takes
        start_time = time.time()

        # Walk through every folder and subfolder under the root directory
        for dirpath, dirnames, filenames in os.walk(root):

            # Combine both folder names and file names to search them together
            all_items = dirnames + filenames


            for item in all_items:
                try:
                    # Apply case sensitivity rules
                    item_name = item if case_sensitive else item.lower()

                    # Check if the search term is found in the current file/folder
                    if query_to_match in item_name:
                        # Get the full path of the item
                        path = Path(dirpath) / item

                        # Collect metadata
                        stats = path.stat()

                        # create a dictionary of the item's details
                        result: dict[str, object] = {
                            "path": str(path),
                            "is_directory": path.is_dir(),
                            "created": datetime.fromtimestamp(stats.st_ctime).strftime("%Y-%m-%d %H:%M:%S"),
                            "modified": datetime.fromtimestamp(stats.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
                        }
                        # Add this dictionary to the results
                        results.append(result)
                except PermissionError:
                    print(f"⚠️ Skipped (no permission): {item}")
                except FileNotFoundError:
                    print(f"⚠️ Skipped (not found): {item}")
                except Exception as e:
                    print(f"⚠️ Error reading {item}: {e}")

        # Record the time after finishing the search
        total_time = time.time()

        # Show summary to the user
        print(f"\n Found {len(results)} matches in {total_time - start_time:.2f} seconds.\n")

        # Return the full list of result dictionaries
        return results

    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        return []
    except KeyError as e:
        print(f"❌ Missing configuration key: {e}")
        return []
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return []