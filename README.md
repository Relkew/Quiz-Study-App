QUIZ APP STUDY GUIDE
====================

A lightweight, general-purpose desktop quiz application built with Python and Tkinter to help you study for any class or subject. It supports custom .txt question banks, embedded diagrams/images, configurable quiz lengths, question shuffling, and a post-quiz review mode with explanations for missed questions.


REQUIREMENTS
------------
- Python 3 (includes tkinter by default on macOS and Windows)
- Pillow (for loading and resizing PNG/JPG images)

Install Pillow in your terminal (Command Prompt / PowerShell on Windows, or Terminal on macOS/Linux):

  macOS / Linux:
    python3 -m pip install pillow

  Windows:
    py -m pip install pillow

  Additional step for Linux (if Tkinter is not pre-installed, e.g., on Ubuntu/Debian):
    sudo apt update && sudo apt install python3-tk


FOLDER STRUCTURE
----------------
Keep your question bank .txt file and your images/ folder in the SAME directory so the app can automatically locate any linked diagrams. You can store multiple .txt files for different classes in the same folder or in separate class folders.

    QuizAppStudyGuide/
    ├── quiz_app.py
    ├── quiz_template.txt
    ├── your_class_questions.txt
    ├── README.txt
    └── images/
        ├── example_diagram.png
        └── another_figure.jpg


HOW TO RUN THE APP
------------------
Option A: Run via Terminal / VS Code (Works on macOS, Windows, and Linux)
Open your terminal, navigate to the folder containing quiz_app.py (using cd path/to/QuizAppStudyGuide), and run:

  macOS / Linux:
    python3 quiz_app.py

  Windows:
    py quiz_app.py

(Alternatively, open quiz_app.py in VS Code and click the Run button.)


Option B: Build a Standalone App (No Terminal or VS Code Needed to Launch)
You can package quiz_app.py into a double-clickable application using PyInstaller. Note that PyInstaller builds executables specifically for the operating system you compile them on.

1. Install PyInstaller:

  macOS / Linux:
    python3 -m pip install pyinstaller

  Windows:
    py -m pip install pyinstaller

2. Navigate to the folder containing quiz_app.py in your terminal and run the build command for your OS:

  macOS (creates "Quiz App Study Guide.app"):
    python3 -m PyInstaller --windowed --name "Quiz App Study Guide" --hidden-import="PIL._tkinter_finder" quiz_app.py

  Windows (creates "Quiz App Study Guide.exe"):
    py -m PyInstaller --windowed --name "Quiz App Study Guide" --hidden-import="PIL._tkinter_finder" quiz_app.py

  Linux (creates a standalone Linux binary "Quiz App Study Guide"):
    python3 -m PyInstaller --windowed --name "Quiz App Study Guide" --hidden-import="PIL._tkinter_finder" quiz_app.py

3. Locate your compiled app inside the newly created dist/ folder:
   - macOS: Move dist/Quiz App Study Guide.app to your Desktop or Applications folder.
   - Windows: Open dist/Quiz App Study Guide/ and create a shortcut to Quiz App Study Guide.exe on your Desktop (or add --onefile to the command above for a single .exe file).
   - Linux: Run ./dist/"Quiz App Study Guide"/"Quiz App Study Guide" or create a desktop launcher.


HOW TO USE THE APP
------------------

1. Start Screen
   - Load Question File...: Click this button to browse your computer and select any compatible .txt question bank (for example, your_class_questions.txt). Once loaded, a green status message confirms how many questions were found.
   - Quiz Length: Choose between "3 Question Quiz", "5 Question Quiz", or "All Questions" from the dropdown menu.
   - Shuffle Questions: Keep this checked to randomize the question order—and pull a fresh random subset each time you take a 3- or 5-question quiz.
   - Start: Begins the quiz.

2. Quiz Screen
   - Displays your current progress, topic, question text, optional image, and multiple-choice options (A-E).
   - Select an answer and click "Next" (or "Finish" on the final question).

3. Score Screen
   - Shows your total score (e.g., 4 / 5) and percentage.
   - See What You Got Wrong: Appears if you missed at least one question. Click it to open the review screen.
   - Reset: Returns to the Start Screen so you can start a new quiz or load a different class file.
   - Close: Exits the application.

4. Review Missed Questions Screen
   - Steps through every question you missed, showing:
       * The question and any associated image
       * Your Answer (highlighted in red)
       * Correct Answer (highlighted in green)
       * Explanation: Why the correct answer is right
   - Use "← Previous" and "Next →" to navigate through missed questions, or click "Quiz Reset" to return to the Start Screen.


CREATING NEW QUESTION BANKS (quiz_template.txt)
-----------------------------------------------
Copy quiz_template.txt and rename it for each subject or exam (e.g., biology_exam1.txt, history_midterm.txt). Separate each question block with ---:

    TOPIC: Subject or Chapter Name (Optional)
    Q: Enter your multiple-choice question here?
    IMAGE: none
    A: First answer option
    B: Second answer option
    C: Third answer option
    D: Fourth answer option
    E: Fifth answer option (optional)
    ANSWER: B
    EXPLANATION: Explain why B is the correct answer here.
    ---

Field Notes:
- TOPIC:       (Optional) Displayed in the header during the quiz and review.
- Q:           (Required) The question text.
- IMAGE:       (Optional) Exact filename of an image inside the images/ folder (e.g., example_diagram.png), or none.
- A: to E:     (Required) Answer choices (you can include 2 to 5 options per question).
- ANSWER:      (Required) The single uppercase letter of the correct choice (A-E).
- EXPLANATION: (Optional) Shown in the "See What You Got Wrong" review screen.
