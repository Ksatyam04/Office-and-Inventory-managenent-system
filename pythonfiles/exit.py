import tkinter as tk

def exit_app(window):
    confirm_win = tk.Toplevel(window)
    confirm_win.title("Exit Confirmation")
    confirm_win.geometry("320x180")
    confirm_win.configure(bg="slate gray")
    confirm_win.resizable(False, False)

    label = tk.Label(confirm_win, text="Are you sure you want to exit?", bg="slate gray", fg="white", font=("times new roman", 14, "bold"))
    label.pack(pady=25)

    button_frame = tk.Frame(confirm_win, bg="slate gray")
    button_frame.pack(pady=10)

    yes_btn = tk.Button(button_frame, text="Yes", bg="green", fg="white", font=("times new roman", 12, "bold"), width=10, cursor="hand2", command=window.destroy)
    yes_btn.grid(row=0, column=1, padx=10)

    no_btn = tk.Button(button_frame, text="No", bg="red", fg="white", font=("times new roman", 12, "bold"), width=10, cursor="hand2", command=confirm_win.destroy)
    no_btn.grid(row=0, column=2, padx=10,)
