# 📂 Auto File Sorter using Python

An intelligent **Python automation project** that automatically organizes files into categorized folders based on their file type. The application monitors a selected directory in real time and moves newly added files into the appropriate folders, helping keep your workspace clean and organized.

---

# 📌 Project Overview

Managing a cluttered Downloads folder can be time-consuming. This project solves that problem by automatically sorting files into folders such as **Images, Videos, Documents, Audio, Code, Archives, Executables,** and **Others**.

The application can either:

* Sort all existing files once and exit, or
* Continuously monitor a folder and automatically organize newly added files in real time.

---

# ✨ Features

* 📁 Automatically organizes files by extension
* 👀 Real-time folder monitoring using Watchdog
* 🗂️ Creates category folders automatically
* 📄 Supports Images, Videos, Audio, Documents, Code, Archives, Executables, and Others
* 🔄 Duplicate file handling with automatic renaming
* 📝 Detailed activity logging
* ⚙️ Command-line interface with custom folder support
* 🚀 One-time sorting mode using `--sort-once`
* 🛡️ Error handling for invalid files and move operations

---

# 🛠️ Technologies Used

* Python 3
* Watchdog Library
* pathlib
* shutil
* logging
* argparse
* os
* sys
* time

---

# 📂 Project Structure

```text
Auto-File-Sorter/
│── auto_file_sorter.py
│── file_sorter.log
│── README.md
```

---

# 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/your-username/Auto-File-Sorter.git
```

### Navigate to the project folder

```bash
cd Auto-File-Sorter
```

### Install the required dependency

```bash
pip install watchdog
```

---

# ▶️ Usage

### Watch the default Downloads folder

```bash
python auto_file_sorter.py
```

### Watch a custom folder

```bash
python auto_file_sorter.py /path/to/folder
```

### Sort existing files once and exit

```bash
python auto_file_sorter.py --sort-once
```

---



# ⚙️ How It Works

1. The program starts by selecting the target folder.
2. Existing files are sorted into category folders.
3. If Watch Mode is enabled, the application continuously monitors the folder.
4. Whenever a new file is added, it detects the file type.
5. The file is moved into the correct category folder.
6. If a file with the same name already exists, the program automatically renames the new file to avoid overwriting.
7. Every operation is recorded in a log file for easy tracking.

---

# 🧠 Python Concepts Demonstrated

* File Handling
* Automation
* Object-Oriented Programming
* Event-Driven Programming
* Functions
* Dictionaries
* Lists
* Path Manipulation
* Exception Handling
* Logging
* Command-Line Arguments
* File System Monitoring

---

# 🎯 Skills Demonstrated

* Python Programming
* Automation Development
* Real-Time File Monitoring
* Clean Code Practices
* Problem Solving
* Modular Programming
* Error Handling
* Logging and Debugging
* Cross-Platform File Management

---

# 📚 Learning Outcomes

Through this project, I gained practical experience in:

* Building automation tools using Python
* Monitoring directories in real time
* Organizing files efficiently
* Handling duplicate filenames safely
* Creating command-line applications
* Writing maintainable and modular code
* Implementing robust error handling and logging

---

# 🔮 Future Enhancements

* Drag-and-drop interface
* Graphical User Interface using Tkinter or PyQt
* Custom user-defined file categories
* Automatic cleanup of empty folders
* Cloud storage integration
* Email notifications after sorting
* Scheduling automatic sorting tasks
* Configuration file support
* Undo last move functionality

---



# 🤝 Contributing

Contributions are welcome! Feel free to fork this repository, improve the project, and submit a pull request.

---



# 👩‍💻 Author

**Palak Bisht**

B.Tech Computer Science Engineering Student

Interested in Python, Automation, Data Analytics, Artificial Intelligence, and Software Development.

⭐ If you found this project useful, consider giving it a star on GitHub!
