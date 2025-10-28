# File Finder App

A Python desktop utility to search, filter, and locate files and folders quickly across your system. Designed for simplicity, speed, and flexibility.

## Table of Contents

- [Features](#features)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Future Improvements](#future-improvements)
- [Contributing](#contributing)
- [Author](#author)

## Features

- 🔍 Fast file and folder search by name.
- 🧠 Smart case sensitivity toggle.
- 🗂️ Custom root search path.
- 📄 Paginated results for large result sets.
- ⚙️ Runtime configuration control.
- 💻 Cross-platform: Windows, macOS, and Linux.

## How It Works

The app scans directories recursively from a chosen root path, matches filenames against the search query, and displays results in paginated lists. Users interact via menus to toggle settings, update paths, and control search preferences.

## Project Structure

## Installation

1. Clone the repository:
```bash
git clone https://github.com/<your-username>/file-finder-app.git
cd file-finder-app
```

2. Create and activate a virtual environment:
```bash
    python -m venv venv
    # On Windows
    venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
```
3. Install dependencies:
```bash
    pip install -r requirements.txt
```
4. Usage: Run the main file to start the app:
```commandline
   python main.py

```

## Configuration
Settings (like root_path and case_sensitivity) are stored in memory at runtime. Extend config.py to load/save settings using JSON or another persistence method.

## Future Improvements
- GUI with Tkinter or PyQt
- File type filters (e.g., .pdf, .txt, .py)
- Save search history
- Multithreading for faster searches
 
## 👤 Author
- Okoroafor Ebubechukwu Covenant
- 📧 [ebubechukwucovenant@gmail.com](mailto:ebubechukwucovenant@gmail.com)
- 