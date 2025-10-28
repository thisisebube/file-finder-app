#config.py
#======== Notes ========#
# This module manages the configuration settings
# for the File Finder application.
# It includes functions to initialize, view, and
# update the app's settings safely.

from pathlib import Path

def init_config() -> dict[str, object]:
    """
    Initialize and return the default configuration dictionary.
    {
        "root_path": "user's default document",
        "case_sensitive": True,
        "display_size": 10,
    :return: dict[str, object]
    """
    try:
        documents = Path.home() / "Documents"
        onedrive_docs = Path.home() / "OneDrive" / "Documents"
        str(onedrive_docs if onedrive_docs.exists() else documents)
    except Exception as e:
        print(f"⚠️ Error while finding default folder: {e}")
        str(Path.home())
    return {
        "root_path": str(Path.home() / "OneDrive/Documents"),
        "case_sensitive": True,
        "display_size": 10,

    }

def update_root_path(config: dict[str,object], new_path: str) -> None:
    """
    Initialize the root search path after validating it exists.
    :param config: The application's configuration dictionary.
    :param new_path: The new directory path to be validated and set as the new root search pth.
    :return: None
    """

    try:
        path = Path(new_path)
        if path.exists() and path.is_dir():
            config["root_path"] = str(path)
            print(f"Root path updated to: {path}")
        else:
            print("⚠\nInvalid path directory. Please enter a valid folder path.")
    except Exception as e:
        print(f"Error updating root path: {e}")

def toggle_case_sensitivity(config: dict[str, object]) -> None:
    """
    Toggle case sensitivity setting (True , False)
    :param config: The application's configuration dictionary.
    :return: None
    """

    try:
        config["case_sensitive"]: dict[str, object] = not config["case_sensitive"]
        print(f"Case sensitivity set to: {config['case_sensitive']}")
    except Exception as e:
        print(f"Error toggling case sensitivity: {e}")

def update_display_size(config: dict[str, object], new_size: int) -> None:
    """
    Update display size - number of results per page, must be between 3 and 20.
    :param config:
    :param new_size:
    :return:
    """
    try:
        if 3 <= new_size <= 20:
            config["display_size"]: dict[str, object] = new_size
            print(f"Display size set to: {new_size}")
        else:
            print("Display size must be between 3 and 20.")
    except Exception as e:
        print(f"Error updating display size: {e}")