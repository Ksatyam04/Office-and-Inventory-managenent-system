import tkinter as tk
from tkinter import messagebox, Toplevel
from PIL import Image, ImageTk
import subprocess
from employees import fetch_employee_data, fetch_employee_for_password_reset
import datetime
import pywhatkit
import pywhatkit as kit

# Admin credentials
admin_credentials = {'admin': 'admin123'}
admin_phone = "123456789"

# === Main Window ===
window = tk.Tk()
window.title("Inventory Management System")
window.geometry("1270x668+0+0")
window.config(bg="white")
window.state('zoomed')

# === Title Bar ===
tk.Label(window, text="Inventory Management System", font=("times new roman", 40, "bold"),
         bg="#3399FF", fg="white").pack(side="top", fill="x")

# === Main Frame ===
main_frame = tk.Frame(window, bg="white")
main_frame.pack(fill="both", expand=True)
main_frame.columnconfigure(0, weight=2)
main_frame.columnconfigure(1, weight=1)

# === Left Frame (Slideshow) ===
left_frame = tk.Frame(main_frame, bg="white")
left_frame.grid(row=0, column=0, sticky="nsew")

img_list = []
for i in range(1, 7):
    img = Image.open(f"img{i}.jpg").resize((800, 600), Image.Resampling.LANCZOS)
    img_list.append(ImageTk.PhotoImage(img))

img_label = tk.Label(left_frame, image=img_list[0], bg="white")
img_label.pack(fill="both", expand=True)

img_index = 0
forward = True

def animate_images():
    global img_index, forward
    img_label.config(image=img_list[img_index])
    img_index = img_index + 1 if forward else img_index - 1
    if img_index == len(img_list) - 1 or img_index == 0:
        forward = not forward
    left_frame.after(1500, animate_images)

animate_images()

# === Right Frame (Login) ===
right_frame = tk.Frame(main_frame, bg="#d3d3d3")
right_frame.grid(row=0, column=1, sticky="nsew", padx=30, pady=30)
right_frame.columnconfigure(0, weight=1)

# User Icon
user_photo = ImageTk.PhotoImage(Image.open("img7.jpg").resize((120, 120), Image.Resampling.LANCZOS))
tk.Label(right_frame, image=user_photo, bg="#d3d3d3").pack(pady=(20, 10))

# Employee ID
tk.Label(right_frame, text="Employee Id", font=("Arial", 13, "bold"), bg="#d3d3d3").pack(pady=(10, 5))
emp_id_entry = tk.Entry(right_frame, font=("Arial", 13), width=22)
emp_id_entry.pack(ipadx=30, ipady=5)

# Password
tk.Label(right_frame, text="Password", font=("Arial", 13, "bold"), bg="#d3d3d3").pack(pady=(20, 5))
password_frame = tk.Frame(right_frame, bg="white")
password_frame.pack(pady=5)

password_entry = tk.Entry(password_frame, font=("Arial", 13), show="*", width=19, bd=0)
password_entry.grid(row=0, column=0, ipadx=30, ipady=5)

show_photo = ImageTk.PhotoImage(Image.open("hide.png").resize((20, 20), Image.Resampling.LANCZOS))
hide_photo = ImageTk.PhotoImage(Image.open("show.png").resize((20, 20), Image.Resampling.LANCZOS))

def toggle_password():
    if password_entry.cget('show') == '':
        password_entry.config(show='*')
        eye_button.config(image=show_photo)
    else:
        password_entry.config(show='')
        eye_button.config(image=hide_photo)

eye_button = tk.Button(password_frame, image=show_photo, bd=0, bg="white", command=toggle_password)
eye_button.grid(row=0, column=1, padx=5)

# === Forgot Password Link ===
def forgot_password_label(event):
    response = messagebox.askyesno("Reset Password", "Do you want to reset your password?")
    if response:
        open_reset_window()

forgot_label = tk.Label(right_frame, text="Forgot Password?", font=("Arial", 11, "underline"), fg="blue",
                        bg="#d3d3d3", cursor="hand2")
forgot_label.pack(pady=(10, 5))
forgot_label.bind("<Button-1>", forgot_password_label)

# === Login Button ===
def login():
    emp_id = emp_id_entry.get()
    password = password_entry.get()
    if emp_id in admin_credentials and admin_credentials[emp_id] == password:
        messagebox.showinfo("Login", "Admin Login Successful")
        window.destroy()
        subprocess.run(["python", "Dashboards.py"])
    elif fetch_employee_data(emp_id, password):
        messagebox.showinfo("Login", "Employee Login Successful")
        window.destroy()
        subprocess.run(["python", "employee_dashboard.py"])
    else:
        messagebox.showerror("Error", "Invalid Credentials")

tk.Button(right_frame, text="Login", font=("Arial", 13, "bold"), bg="#3399FF", fg="white",
          command=login).pack(pady=20, ipadx=30, ipady=5)

# === Reset Window ===
def open_reset_window():
    reset_window = Toplevel(window)
    reset_window.title("Reset Password")
    reset_window.geometry("900x500+250+100")
    reset_window.config(bg="white")
    reset_window.state('zoomed')  # ✅ Added: Open the window in maximized state

   # reset_window.resizable(True, False)  # ✅ Allow maximize/minimize
    reset_window.focus_force()
    reset_window.grab_set()

    # Title
    tk.Label(reset_window, text="Reset Password Request", font=("times new roman", 20, "bold"),
             bg="#0f4d7d", fg="white").place(x=0, y=0, relwidth=1, height=50)

    # Arrow and Logo
    arrow_img = ImageTk.PhotoImage(Image.open('arrow.png').resize((30, 30)))
    logo_img = ImageTk.PhotoImage(Image.open('img9.png').resize((600, 500)))
    reset_window.image_refs = (arrow_img, logo_img)

    # Left Frame
    left = tk.Frame(reset_window, bg="white")
    left.place(x=0, y=50, relwidth=0.5, relheight=1)
    tk.Button(left, image=arrow_img, bd=0, bg="white", command=reset_window.destroy).place(x=10, y=10)
    tk.Label(left, image=logo_img, bg="white").place(relx=0.1, rely=0.2)

    # Right Frame
    right = tk.Frame(reset_window, bg="white")
    right.place(relx=0.5, y=50, relwidth=0.5, relheight=1)

    tk.Label(right, text="Employee ID", font=("times new roman", 14, "bold"), bg="white").grid(row=0, column=0, padx=20, pady=20, sticky="w")
    id_entry = tk.Entry(right, font=("times new roman", 14), bg="lightyellow", width=30)
    id_entry.grid(row=0, column=1, pady=20)

    tk.Label(right, text="Employee Name", font=("times new roman", 14, "bold"), bg="white").grid(row=1, column=0, padx=20, pady=10, sticky="w")
    name_entry = tk.Entry(right, font=("times new roman", 14), bg="lightyellow", width=30)
    name_entry.grid(row=1, column=1, pady=10)

    tk.Label(right, text="Contact Number", font=("times new roman", 14, "bold"), bg="white").grid(row=2, column=0, padx=20, pady=10, sticky="w")
    contact_entry = tk.Entry(right, font=("times new roman", 14), bg="lightyellow", width=30)
    contact_entry.grid(row=2, column=1, pady=10)

    verified = {'status': False}

    def confirm_data():
        emp_id = id_entry.get().strip()
        emp_name = name_entry.get().strip()

        if not emp_id or not emp_name:
            messagebox.showerror("Error", "All fields required!", parent=reset_window)
            return

        employee = fetch_employee_for_password_reset(emp_id, emp_name)

        if employee:  # now checks if full data is returned
            messagebox.showinfo("Valid", "Employee verified. You can now send the reset request.", parent=reset_window)
            send_btn.config(state="normal", cursor="hand2")
            verified['status'] = True
        else:
            messagebox.showerror("Invalid", "Employee ID or Name is incorrect.", parent=reset_window)
            send_btn.config(state="disabled", cursor="arrow")
            verified['status'] = False

    def send_request():
        if not verified['status']:
            messagebox.showwarning("Not Verified", "Please verify employee details first.", parent=reset_window)
            return
        emp_id = id_entry.get().strip()
        emp_name = name_entry.get().strip()
        emp_contact = contact_entry.get().strip()
        now = datetime.datetime.now()
        try:

            pywhatkit.sendwhatmsg_instantly(
                phone_no=admin_phone,  # Admin phone number
                message=f"Password reset request:\nEmployee ID: {emp_id}\nName: {emp_name}\nContact: {emp_contact}",
                wait_time=30,  # Delay in seconds before sending the message
                tab_close=True  # Close the tab after sending the message
               )
            
            messagebox.showinfo("Sent", "Reset request sent via WhatsApp.", parent=reset_window)
        except Exception as e:
            messagebox.showerror("Failed", f"Failed to send message: {e}", parent=reset_window)

    def clear_fields():
        id_entry.delete(0, 'end')
        name_entry.delete(0, 'end')
        contact_entry.delete(0, 'end')
        verified['status'] = False
        send_btn.config(state="disabled", cursor="arrow")

    btn_frame = tk.Frame(right, bg="white")
    btn_frame.grid(row=4, column=0, columnspan=2, pady=40)

    tk.Button(btn_frame, text="Confirm", font=("times new roman", 14, "bold"), bg="#0f4d7d",
              fg="white", width=12, height=2, command=confirm_data).grid(row=0, column=0, padx=10)  # ✅ height added

    send_btn = tk.Button(btn_frame, text="Send", font=("times new roman", 14, "bold"), bg="green",
                         fg="white", width=12, height=2, state="disabled", cursor="arrow", command=send_request)
    send_btn.grid(row=0, column=1, padx=10)  

    tk.Button(btn_frame, text="Clear", font=("times new roman", 14, "bold"), bg="gray",
              fg="white", width=12, height=2, command=clear_fields).grid(row=0, column=2, padx=10)  # ✅ height added
# Run the App
window.mainloop()
