import os
import random
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

# Pillow is used to load PNG/JPG diagrams cleanly
try:
    from PIL import Image, ImageTk
    HAS_PIL = True
except ImportError:
    HAS_PIL = False


def load_questions(filepath):
    """Reads questions, options, images, answers, and optional explanations from a .txt file."""
    if not filepath or not os.path.exists(filepath):
        return []

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read().strip()

    raw_blocks = [b.strip() for b in content.split("---") if b.strip()]
    questions = []

    for block in raw_blocks:
        q_data = {
            "topic": "",
            "question": "",
            "image": None,
            "options": {},
            "answer": "",
            "explanation": ""
        }
        for line in block.splitlines():
            line = line.strip()
            if line.startswith("TOPIC:"):
                q_data["topic"] = line[6:].strip()
            elif line.startswith("Q:"):
                q_data["question"] = line[2:].strip()
            elif line.startswith("IMAGE:"):
                img_name = line[6:].strip()
                if img_name.lower() != "none" and img_name != "":
                    q_data["image"] = img_name
            elif line.startswith("ANSWER:"):
                q_data["answer"] = line[7:].strip().upper()
            elif line.startswith("EXPLANATION:"):
                q_data["explanation"] = line[12:].strip()
            elif len(line) > 2 and line[0] in "ABCDE" and line[1] == ":":
                q_data["options"][line[0]] = line[2:].strip()

        if q_data["question"] and q_data["options"] and q_data["answer"]:
            questions.append(q_data)

    return questions


class StudyGuideApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz App Study Guide")
        self.root.geometry("780x700")
        self.root.minsize(660, 560)

        self.all_questions = []
        self.loaded_filepath = None
        self.image_base_dir = ""

        self.quiz_questions = []
        self.missed_questions = []
        self.current_index = 0
        self.review_index = 0
        self.score = 0

        self.shuffle_var = tk.BooleanVar(value=True)
        self.quiz_length_var = tk.StringVar(value="All Questions")
        self.selected_answer = tk.StringVar(value="")
        self.current_photo = None  # Keeps a reference so Tkinter doesn't garbage-collect images

        self.container = tk.Frame(self.root, padx=30, pady=25)
        self.container.pack(fill="both", expand=True)

        self.show_start_screen()

    def clear_screen(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def make_button(self, parent, text, command, bg="#1C4E9C", hover_bg="#143A75", width=16, font_size=14, pady=10, enabled=True):
        if not enabled:
            return tk.Label(
                parent,
                text=text,
                font=("Helvetica", font_size, "bold"),
                bg="#A0AEC0",
                fg="#EDF2F7",
                width=width,
                pady=pady
            )

        btn = tk.Label(
            parent,
            text=text,
            font=("Helvetica", font_size, "bold"),
            bg=bg,
            fg="white",
            width=width,
            pady=pady,
            cursor="hand2"
        )
        btn.bind("<Button-1>", lambda e: command())
        btn.bind("<Enter>", lambda e: btn.config(bg=hover_bg))
        btn.bind("<Leave>", lambda e: btn.config(bg=bg))
        return btn

    # ---------------- SCREEN 1: START ----------------
    def show_start_screen(self):
        self.clear_screen()

        tk.Label(
            self.container,
            text="Quiz App\nStudy Guide",
            font=("Helvetica", 24, "bold"),
            justify="center"
        ).pack(pady=(50, 15))

        if self.loaded_filepath:
            filename = os.path.basename(self.loaded_filepath)
            status_text = f"Loaded {len(self.all_questions)} questions from: {filename}"
            status_color = "#2f855a"
        else:
            status_text = "No question file loaded yet."
            status_color = "#555555"

        tk.Label(
            self.container,
            text=status_text,
            font=("Helvetica", 12),
            fg=status_color
        ).pack(pady=(0, 20))

        self.make_button(
            self.container,
            text="Load Question File...",
            command=self.browse_file,
            width=20,
            font_size=13,
            pady=8
        ).pack(pady=10)

        # Quiz Length Dropdown
        length_frame = tk.Frame(self.container)
        length_frame.pack(pady=12)

        tk.Label(
            length_frame,
            text="Quiz Length:",
            font=("Helvetica", 13)
        ).pack(side="left", padx=(0, 8))

        ttk.Combobox(
            length_frame,
            textvariable=self.quiz_length_var,
            values=["5 Question Quiz", "10 Question Quiz", "15 Question Quiz", "25 Question Quiz", "50 Question Quiz", "75 Question Quiz", "100 Question Quiz", "All Questions"],
            state="readonly",
            font=("Helvetica", 12),
            width=16
        ).pack(side="left")

        tk.Checkbutton(
            self.container,
            text="Shuffle Questions",
            variable=self.shuffle_var,
            font=("Helvetica", 13)
        ).pack(pady=10)

        self.make_button(
            self.container,
            text="Start",
            command=self.start_quiz,
            width=16,
            font_size=15,
            pady=12
        ).pack(pady=20)

    def browse_file(self):
        filepath = filedialog.askopenfilename(
            title="Select a Question File",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if not filepath:
            return

        questions = load_questions(filepath)
        if not questions:
            messagebox.showwarning(
                "No Questions Found",
                "The selected file was opened, but no valid questions were found.\n"
                "Make sure it uses the Q:, A:, ANSWER:, and --- format."
            )
            return

        self.all_questions = questions
        self.loaded_filepath = filepath
        self.image_base_dir = os.path.dirname(filepath)
        self.show_start_screen()

    def start_quiz(self):
        if not self.all_questions:
            messagebox.showwarning("No File Loaded", "Please click 'Load Question File...' first.")
            return

        self.quiz_questions = list(self.all_questions)
        if self.shuffle_var.get():
            random.shuffle(self.quiz_questions)

        choice = self.quiz_length_var.get()
        if choice == "5 Question Quiz":
            self.quiz_questions = self.quiz_questions[:5]
        elif choice == "10 Question Quiz":
            self.quiz_questions = self.quiz_questions[:10]
        elif choice == "15 Question Quiz":
            self.quiz_questions = self.quiz_questions[:15]
        elif choice == "25 Question Quiz":
            self.quiz_questions = self.quiz_questions[:25]
        elif choice == "50 Question Quiz":
            self.quiz_questions = self.quiz_questions[:50]
        elif choice == "75 Question Quiz":
            self.quiz_questions = self.quiz_questions[:75]
        elif choice == "100 Question Quiz":
            self.quiz_questions = self.quiz_questions[:100]

        self.current_index = 0
        self.score = 0
        self.missed_questions = []
        self.show_question_screen()

    # ---------------- SCREEN 2: QUESTION ----------------
    def show_question_screen(self):
        self.clear_screen()
        q = self.quiz_questions[self.current_index]
        self.selected_answer.set("")

        # Header (Progress + Topic)
        header_text = f"Question {self.current_index + 1} of {len(self.quiz_questions)}"
        if q["topic"]:
            header_text += f"  •  {q['topic']}"
        tk.Label(
            self.container,
            text=header_text,
            font=("Helvetica", 11, "bold"),
            fg="#555555"
        ).pack(anchor="w", pady=(0, 10))

        # Question Text
        tk.Label(
            self.container,
            text=q["question"],
            font=("Helvetica", 13),
            wraplength=700,
            justify="left"
        ).pack(anchor="w", pady=(0, 15))

        # Optional Picture
        if q["image"]:
            img_path = os.path.join(self.image_base_dir, "images", q["image"])
            if os.path.exists(img_path) and HAS_PIL:
                img = Image.open(img_path)
                img.thumbnail((420, 210))
                self.current_photo = ImageTk.PhotoImage(img)
                tk.Label(self.container, image=self.current_photo).pack(pady=(0, 15))
            else:
                tk.Label(
                    self.container,
                    text=f"[Image not found: {img_path}]",
                    font=("Helvetica", 10, "italic"),
                    fg="#a00000"
                ).pack(pady=(0, 15))

        # Answer Choices
        options_frame = tk.Frame(self.container)
        options_frame.pack(fill="x", pady=5)

        for key in sorted(q["options"].keys()):
            tk.Radiobutton(
                options_frame,
                text=f"{key}.  {q['options'][key]}",
                variable=self.selected_answer,
                value=key,
                font=("Helvetica", 12),
                wraplength=660,
                justify="left",
                anchor="w",
                pady=4
            ).pack(fill="x", anchor="w")

        # Next / Finish Button
        btn_text = "Finish" if self.current_index == len(self.quiz_questions) - 1 else "Next"
        self.make_button(
            self.container,
            text=btn_text,
            command=self.submit_answer,
            width=14,
            font_size=13,
            pady=8
        ).pack(side="bottom", anchor="e", pady=15)

    def submit_answer(self):
        choice = self.selected_answer.get()
        if not choice:
            messagebox.showwarning("Select an Answer", "Please select an answer before continuing.")
            return

        current_q = self.quiz_questions[self.current_index]
        if choice == current_q["answer"]:
            self.score += 1
        else:
            self.missed_questions.append({
                "question_data": current_q,
                "user_choice": choice
            })

        self.current_index += 1
        if self.current_index < len(self.quiz_questions):
            self.show_question_screen()
        else:
            self.show_score_screen()

    # ---------------- SCREEN 3: SCORE ----------------
    def show_score_screen(self):
        self.clear_screen()
        total = len(self.quiz_questions)
        pct = (self.score / total) * 100 if total > 0 else 0.0

        tk.Label(
            self.container,
            text="Score",
            font=("Helvetica", 28, "bold")
        ).pack(pady=(70, 20))

        tk.Label(
            self.container,
            text=f"{self.score} / {total}",
            font=("Helvetica", 24)
        ).pack(pady=5)

        tk.Label(
            self.container,
            text=f"{pct:.1f}%",
            font=("Helvetica", 22, "bold"),
            fg="#1C4E9C"
        ).pack(pady=(5, 40))

        btn_frame = tk.Frame(self.container)
        btn_frame.pack(pady=10)

        if self.missed_questions:
            self.make_button(
                btn_frame,
                text="See What You Got Wrong",
                command=self.start_review,
                width=22,
                font_size=13,
                pady=10
            ).pack(side="left", padx=10)

        self.make_button(
            btn_frame,
            text="Reset",
            command=self.show_start_screen,
            width=12,
            font_size=13,
            pady=10
        ).pack(side="left", padx=10)

        self.make_button(
            btn_frame,
            text="Close",
            command=self.root.destroy,
            bg="#C53030",
            hover_bg="#9B2C2C",
            width=12,
            font_size=13,
            pady=10
        ).pack(side="left", padx=10)

    # ---------------- SCREEN 4: REVIEW MISSED ----------------
    def start_review(self):
        self.review_index = 0
        self.show_review_screen()

    def show_review_screen(self):
        self.clear_screen()
        item = self.missed_questions[self.review_index]
        q = item["question_data"]
        user_choice = item["user_choice"]
        correct_key = q["answer"]

        # Header
        header_text = f"Missed Question {self.review_index + 1} of {len(self.missed_questions)}"
        if q["topic"]:
            header_text += f"  •  {q['topic']}"
        tk.Label(
            self.container,
            text=header_text,
            font=("Helvetica", 11, "bold"),
            fg="#555555"
        ).pack(anchor="w", pady=(0, 10))

        # Question Text
        tk.Label(
            self.container,
            text=q["question"],
            font=("Helvetica", 13),
            wraplength=700,
            justify="left"
        ).pack(anchor="w", pady=(0, 12))

        # Optional Picture
        if q["image"]:
            img_path = os.path.join(self.image_base_dir, "images", q["image"])
            if os.path.exists(img_path) and HAS_PIL:
                img = Image.open(img_path)
                img.thumbnail((360, 175))
                self.current_photo = ImageTk.PhotoImage(img)
                tk.Label(self.container, image=self.current_photo).pack(pady=(0, 12))

        # Your Answer (Red)
        user_text = q["options"].get(user_choice, "")
        tk.Label(
            self.container,
            text=f"Your Answer:  {user_choice}. {user_text}",
            font=("Helvetica", 12, "bold"),
            fg="#C53030",
            wraplength=700,
            justify="left"
        ).pack(anchor="w", pady=(4, 4))

        # Correct Answer (Green)
        correct_text = q["options"].get(correct_key, "")
        tk.Label(
            self.container,
            text=f"Correct Answer:  {correct_key}. {correct_text}",
            font=("Helvetica", 12, "bold"),
            fg="#2F855A",
            wraplength=700,
            justify="left"
        ).pack(anchor="w", pady=(4, 14))

        # Explanation Box
        explanation_text = q["explanation"] if q["explanation"] else (
            "No explanation is included in questions.txt for this question yet."
        )
        exp_frame = tk.Frame(self.container, bg="#EDF2F7", padx=14, pady=12, highlightbackground="#CBD5E0", highlightthickness=1)
        exp_frame.pack(fill="x", pady=(0, 15))

        tk.Label(
            exp_frame,
            text=f"Why {correct_key} is correct:",
            font=("Helvetica", 12, "bold"),
            bg="#EDF2F7",
            fg="#1A202C"
        ).pack(anchor="w", pady=(0, 4))

        tk.Label(
            exp_frame,
            text=explanation_text,
            font=("Helvetica", 12),
            bg="#EDF2F7",
            fg="#2D3748",
            wraplength=670,
            justify="left"
        ).pack(anchor="w")

        # Bottom Navigation Bar (Previous, Next, Reset)
        nav_frame = tk.Frame(self.container)
        nav_frame.pack(side="bottom", fill="x", pady=10)

        self.make_button(
            nav_frame,
            text="← Previous",
            command=self.prev_review,
            width=12,
            font_size=13,
            pady=8,
            enabled=(self.review_index > 0)
        ).pack(side="left")

        self.make_button(
            nav_frame,
            text="Next →",
            command=self.next_review,
            width=12,
            font_size=13,
            pady=8,
            enabled=(self.review_index < len(self.missed_questions) - 1)
        ).pack(side="left", padx=12)

        self.make_button(
            nav_frame,
            text="Quiz Reset",
            command=self.show_start_screen,
            width=12,
            font_size=13,
            pady=8
        ).pack(side="right")

    def prev_review(self):
        if self.review_index > 0:
            self.review_index -= 1
            self.show_review_screen()

    def next_review(self):
        if self.review_index < len(self.missed_questions) - 1:
            self.review_index += 1
            self.show_review_screen()


if __name__ == "__main__":
    root = tk.Tk()
    app = StudyGuideApp(root)
    root.mainloop()