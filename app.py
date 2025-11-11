import tkinter as tk
import random

# Load questions from file
def load_questions(filename="questions.txt"):
    questions = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            if "|" in line:
                q, a = line.strip().split("|", 1)
                questions.append((q, a))
    return questions

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Question App")
        self.root.geometry("500x300")

        self.questions = load_questions()
        self.index = 0
        self.showing_answer = False

        # UI Elements
        self.label = tk.Label(root, text="Click Start to begin!", wraplength=400, font=("Arial", 12))
        self.label.pack(pady=40)

        self.start_button = tk.Button(root, text="Start", command=self.start_quiz, width=10)
        self.start_button.pack(pady=5)

        self.answer_button = tk.Button(root, text="Answer", command=self.show_answer, width=10, state="disabled")
        self.answer_button.pack(pady=5)

        self.prev_button = tk.Button(root, text="Previous", command=self.prev_question, width=10, state="disabled")
        self.prev_button.pack(side="left", padx=60, pady=20)

        self.next_button = tk.Button(root, text="Next", command=self.next_question, width=10, state="disabled")
        self.next_button.pack(side="right", padx=60, pady=20)

    def start_quiz(self):
        self.index = random.randint(0, len(self.questions)-1)
        self.show_question()
        self.start_button.config(state="disabled")
        self.answer_button.config(state="normal")
        self.next_button.config(state="normal")
        self.prev_button.config(state="normal")

    def show_question(self):
        self.showing_answer = False
        q, _ = self.questions[self.index]
        self.label.config(text=f"Q: {q}")

    def show_answer(self):
        if not self.showing_answer:
            _, a = self.questions[self.index]
            self.label.config(text=f"A: {a}")
            self.showing_answer = True
        else:
            self.show_question()

    def next_question(self):
        self.index = (self.index + 1) % len(self.questions)
        self.show_question()

    def prev_question(self):
        self.index = (self.index - 1) % len(self.questions)
        self.show_question()

# Run the app
root = tk.Tk()
app = QuizApp(root)
root.mainloop()

