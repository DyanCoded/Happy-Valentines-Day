import tkinter as tk
from tkinter import messagebox
import webbrowser
import os

# Configuration: Update these with your real info!
TARGET_NAME = "kea" or "keamogetswe" 
CHALLENGES = [
    {
        "question": "Who said 'I Love You' first? (Ntsika or Kea)",
        "answer": "kea",
        "hint": "What do you mean you need a HINT!"
    },
    {
        "question": "What is the name of my favorite football team?",
        "answer": "liverpool",
        "hint": "You'll never walk alone... remember?"
    },
    {
        "question": "Finish the sentence 'Would you make it...?'",
        "answer": "rain",
        "hint": "What did Ted learn to stop a girl from leaving? I forgot which girl he did this for."
    },
    {
        "question": "Which of your friends made us possible? Without her we probably wouldn't have happened?",
        "answer": "lauren",
        "hint": "I said she has a huge girl crush on you."
    }
]

class LoveLockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Verification Required")
        self.root.geometry("400x250")
        self.current_step = -1 # -1 is the Name check, 0+ are CHALLENGES
        
        self.label = tk.Label(root, text="Please enter your name:", pady=20, font=("Arial", 11))
        self.label.pack()
        
        self.entry = tk.Entry(root, width=30)
        self.entry.pack(pady=10)
        
        self.submit_btn = tk.Button(root, text="Verify", command=self.check_answer, bg="#d63384", fg="white")
        self.submit_btn.pack(pady=20)

    def check_answer(self):
        user_input = self.entry.get().strip().lower()
        
        # Step 1: Check Name
        if self.current_step == -1:
            if user_input == TARGET_NAME:
                self.current_step = 0
                self.entry.delete(0, tk.END)
                self.update_ui_for_question()
            else:
                messagebox.showerror("Error", "Access Denied. Identity not recognized.")
        
        # Step 2: Check Quiz Questions
        else:
            correct_ans = CHALLENGES[self.current_step]["answer"]
            if user_input == correct_ans:
                self.current_step += 1
                self.entry.delete(0, tk.END)
                
                if self.current_step < len(CHALLENGES):
                    self.update_ui_for_question()
                else:
                    self.unlock_letter()
            else:
                hint = CHALLENGES[self.current_step]["hint"]
                messagebox.showinfo("Wait a minute...", f"Wrong! Hint: {hint}")

    def update_ui_for_question(self):
        q_text = CHALLENGES[self.current_step]["question"]
        self.label.config(text=f"Security Question {self.current_step + 1}:\n\n{q_text}")

    def unlock_letter(self):
        self.root.destroy()
        # Path to your pre-designed HTML
        file_path = os.path.abspath("love_letter.html")
        webbrowser.open(f"file://{file_path}")

if __name__ == "__main__":
    root = tk.Tk()
    app = LoveLockApp(root)
    root.mainloop()