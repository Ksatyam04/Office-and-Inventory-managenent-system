from tkinter import *
from tkinter import ttk
from tkcalendar import DateEntry
import os
import pymysql
from PIL import Image, ImageTk
from datetime import datetime
import subprocess
import sys


window = Tk()

window.title('Office and Inventory Management system')
window.state('zoomed')  # Open in full screen (Windows only)
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()


window.config(bg='white')
global back_image
back_image = PhotoImage(file='arrow.png')
back_image = back_image.subsample(2,2)  # 2x smaller (increase numbers for smaller size)


# Background Image
bg_Image = PhotoImage(file='inventory.png')  # Replace with your actual background image path

# Title Label
titleLabel = Label(window, image=bg_Image, compound=LEFT, text='Inventory Management System',
                   font=('times new roman', 40, 'bold'), bg='#010c48', fg='white', anchor='w', padx=20)
titleLabel.place(x=0, y=0, relwidth=1)

# Logout Button
logoutButton = Button(window, text='Logout', font=('times new roman', 20, 'bold'), fg='#010c48')
logoutButton.place(relx=1.0, x=-10, y=10, anchor='ne')



def update_date_time():
    current_time = datetime.now().strftime("%I:%M:%S %p")
    current_date = datetime.now().strftime("%d-%m-%Y")
    subtitleLabel.config(text=f'Welcome employee    \t\t Date: {current_date} \t\t Time: {current_time}')
    subtitleLabel.after(1000, update_date_time)  # Call this function again after 1 second

subtitleLabel = Label(window, text='', font=('times new roman', 15), fg='white', bg='gray')
subtitleLabel.place(x=0, y=70, relwidth=1)

# Start updating date and time
update_date_time()







# Left Frame
left_width = int(screen_width * 0.3)
middle_width = int(screen_width * 0.4)
right_width = int(screen_width * 0.3)
frame_height = screen_height - 102  # Below subtitle


# === Left Frame: All Products ===
left_frame = Frame(window, bd=3, relief=RIDGE)
left_frame.place(x=0, y=102, width=left_width, height=frame_height)

left_title = Label(left_frame, text="All Products", font=("times new roman", 20, "bold"), bg="#03305a", fg="white")
left_title.pack(fill=X)

back_button = Button(left_frame, image=back_image, bd=0, cursor='hand2', bg='white',height=20, width=20,
                     command=lambda: go_back())
back_button.place(x=4, y=5)  # Adjusted position to be inside subtitleLabel

def go_back():
    # Launch login.py before destroying current window
    subprocess.Popen(
        [sys.executable, os.path.abspath("log_in_dashboard.py")],
        creationflags=subprocess.CREATE_NO_WINDOW
)
    window.destroy()




search_frame = Frame(left_frame, bd=2, relief=RIDGE)
search_frame.place(x=2, y=40, width=450, height=130)  # Increased height for extra space

search_lbl = Label(search_frame, text="Product Name", font=("times new roman", 15, "bold"))
search_lbl.place(x=5, y=5)

search_txt = Entry(search_frame, font=("times new roman", 15), bg="lightyellow")
search_txt.place(x=150, y=5, width=220)

# Now place Search and Show All buttons centered below the entry field
search_btn = Button(search_frame, text="Search", font=("times new roman", 13, "bold"), bg="#03305a", fg="white")
search_btn.place(x=100, y=60, width=100, height=30)

showall_btn = Button(search_frame, text="Show All", font=("times new roman", 13, "bold"), bg="#03305a", fg="white")
showall_btn.place(x=230, y=60, width=120, height=30)

product_frame = Frame(left_frame, bd=3, relief=RIDGE)
product_frame.place(x=2, y=140, width=450, height=540)

product_scroll_x = Scrollbar(product_frame, orient=HORIZONTAL)
product_scroll_y = Scrollbar(product_frame, orient=VERTICAL)
product_table = ttk.Treeview(product_frame, columns=("id", "name", "price", "qty"), xscrollcommand=product_scroll_x.set, yscrollcommand=product_scroll_y.set)

product_scroll_x.pack(side=BOTTOM, fill=X)
product_scroll_y.pack(side=RIGHT, fill=Y)
product_scroll_x.config(command=product_table.xview)
product_scroll_y.config(command=product_table.yview)

product_table.heading("id", text="ID")
product_table.heading("name", text="Name")
product_table.heading("price", text="Price")
product_table.heading("qty", text="Quantity")
product_table['show'] = 'headings'
product_table.pack(fill=BOTH, expand=1)

# === Middle Frame ===
middle_frame = Frame(window, bd=3, relief=RIDGE)
middle_frame.place(x=left_width, y=102, width=middle_width, height=frame_height)

middle_title = Label(middle_frame, text="Customer Details", font=("times new roman", 20, "bold"), bg="#03305a", fg="white")
middle_title.pack(fill=X)

cust_lbl = Label(middle_frame, text="Name", font=("times new roman", 15, "bold"))
cust_lbl.place(x=10, y=40)

cust_entry = Entry(middle_frame, font=("times new roman", 15), bg="lightyellow")
cust_entry.place(x=100, y=40, width=150)

contact_lbl = Label(middle_frame, text="Contact No.", font=("times new roman", 15, "bold"))
contact_lbl.place(x=260, y=40)

contact_entry = Entry(middle_frame, font=("times new roman", 15), bg="lightyellow")
contact_entry.place(x=370, y=40, width=210)

calc_title = Label(middle_frame, text="Calculator", font=("times new roman", 15, "bold"), bd=2, relief=RIDGE)
calc_title.place(x=10, y=140, width=220)

calc_entry = Entry(middle_frame, font=("times new roman", 15), bd=2, relief=RIDGE, justify=RIGHT)
calc_entry.place(x=10, y=170, width=220, height=30)

btn_text = ("7", "8", "9", "+",
            "4", "5", "6", "-",
            "1", "2", "3", "*",
            "Ans", "Clear", "0", "/")

btn_frame = Frame(middle_frame, bd=2, relief=RIDGE)
btn_frame.place(x=10, y=210, width=220, height=380)  # adjust height as needed

# Proper layout with correct binding
i = 0
for r in range(4):
    for c in range(4):
        text = btn_text[i]
        btn = Button(btn_frame, text=text, font=("times new roman", 13, "bold"), width=4, height=2,
                     command=lambda x=text: calc_click(x))
        btn.grid(row=r, column=c, padx=2, pady=2)  # added padding
        i += 1

def calc_click(btn):
    if btn == "Clear":
        calc_entry.delete(0, END)
    elif btn == "Ans":
        try:
            result = str(eval(calc_entry.get()))
            calc_entry.delete(0, END)
            calc_entry.insert(END, result)
        except:
            calc_entry.delete(0, END)
            calc_entry.insert(END, "Error")
    else:
        calc_entry.insert(END, btn)
cart_frame = Frame(middle_frame, bd=2, relief=RIDGE)
cart_frame.place(x=250, y=140, width=360, height=400)

cart_title = Label(cart_frame, text="My Cart\tTotal Products: 2", font=("times new roman", 13, "bold"))
cart_title.pack(side=TOP, fill=X)

cart_scroll_x = Scrollbar(cart_frame, orient=HORIZONTAL)
cart_scroll_y = Scrollbar(cart_frame, orient=VERTICAL)
cart_table = ttk.Treeview(cart_frame, columns=("id",), xscrollcommand=cart_scroll_x.set, yscrollcommand=cart_scroll_y.set)

cart_scroll_x.pack(side=BOTTOM, fill=X)
cart_scroll_y.pack(side=RIGHT, fill=Y)
cart_scroll_x.config(command=cart_table.xview)
cart_scroll_y.config(command=cart_table.yview)

cart_table['show'] = 'headings'
cart_table.heading("id", text="ID")
cart_table.pack(fill=BOTH, expand=1)

small_frame = Frame(middle_frame, bd=2, relief=RIDGE)
small_frame.place(x=0, y=550, relwidth=1, height=130)  # Increased height

# Labels
product_name_lbl = Label(small_frame, text="Product Name", font=("times new roman", 13, "bold"))
product_name_lbl.place(x=10, y=6)

price_lbl = Label(small_frame, text="Price", font=("times new roman", 13, "bold"))
price_lbl.place(x=240, y=6)

qty_lbl = Label(small_frame, text="Quantity", font=("times new roman", 13, "bold"))
qty_lbl.place(x=450, y=6)

# Entry fields
product_name_entry = Entry(small_frame, font=("times new roman", 13), bg="lightyellow")
product_name_entry.place(x=10, y=30, width=150)

price_entry = Entry(small_frame, font=("times new roman", 13), bg="lightyellow")
price_entry.place(x=240, y=30, width=160)   

qty_entry = Entry(small_frame, font=("times new roman", 13), bg="lightyellow")
qty_entry.place(x=450, y=30, width=140)

# Bottom row

stock_var = StringVar()
stock_var.set("0")  # Default value; you can update it later

# In stock label
instock_lbl = Label(small_frame, text="In stock:", font=("times new roman", 13))
instock_lbl.place(x=10, y=75)

# In stock display (non-editable)
instock_value_lbl = Label(small_frame, textvariable=stock_var, font=("times new roman", 13, "bold"), width=5, relief=RIDGE)
instock_value_lbl.place(x=90, y=75)



clear_btn = Button(small_frame, text="Clear", font=("times new roman", 13, "bold"), bg="#03305a", fg="white")
clear_btn.place(x=240, y=70, width=100, height=30)

add_update_btn = Button(small_frame, text="Add/Update Cart", font=("times new roman", 13, "bold"), bg="#03305a", fg="white")
add_update_btn.place(x=450, y=70, width=150, height=30)

# === Right Frame: Billing Area ===
right_frame = Frame(window, bd=3, relief=RIDGE)
right_frame.place(x=left_width + middle_width, y=102, width=right_width, height=frame_height)

bill_title = Label(right_frame, text="Customer Billing Area", font=("times new roman", 20, "bold"), bg="#03305a", fg="white")
bill_title.pack(fill=X)

bill_frame = Frame(right_frame, bd=2, relief=RIDGE)
bill_frame.place(x=0, y=40, relwidth=1, height=500)

scroll_y = Scrollbar(bill_frame, orient=VERTICAL)
scroll_x = Scrollbar(bill_frame, orient=HORIZONTAL)

bill_area = Text(bill_frame, yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set, bg="lightyellow")
scroll_y.pack(side=RIGHT, fill=Y)
scroll_x.pack(side=BOTTOM, fill=X)
scroll_y.config(command=bill_area.yview)
scroll_x.config(command=bill_area.xview)
bill_area.pack(fill=BOTH, expand=1)

summary_frame = Frame(right_frame, bd=2, relief=RIDGE)
summary_frame.place(x=0, y=550, relwidth=1, height=130)

bill_amt_lbl = Label(summary_frame, text="Bill Amount (Rs.)\n5100.0", font=("times new roman", 13, "bold"), bd=2, relief=RIDGE)
bill_amt_lbl.place(x=10, y=10, width=140, height=40)

discount_lbl = Label(summary_frame, text="Discount\n5%", font=("times new roman", 13, "bold"), bd=2, relief=RIDGE)
discount_lbl.place(x=170, y=10, width=100, height=40)

net_pay_lbl = Label(summary_frame, text="Net Pay (Rs.)\n4845.0", font=("times new roman", 13, "bold"), bd=2, relief=RIDGE)
net_pay_lbl.place(x=290, y=10, width=140, height=40)

generate_btn = Button(summary_frame, text="Generate Bill", font=("times new roman", 13, "bold"), bg="white")
generate_btn.place(x=10, y=60, width=140, height=30)

print_btn = Button(summary_frame, text="Print", font=("times new roman", 13, "bold"), bg="#03305a", fg="white")
print_btn.place(x=170, y=60, width=100, height=30)

clear_all_btn = Button(summary_frame, text="Clear All", font=("times new roman", 13, "bold"), bg="#03305a", fg="white")
clear_all_btn.place(x=290, y=60, width=140, height=30)

# === Add arrow image ===


# Run the application
window.mainloop()
