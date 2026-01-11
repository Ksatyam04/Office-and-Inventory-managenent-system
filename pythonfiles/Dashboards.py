from tkinter import *
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import os
import pymysql 
from datetime import datetime

from employees import employee_form
from supplier import supplier_form
from category import category_form
from products import product_form
from exit import exit_app
from sales import sales_form  


def connect_database():
    try:
        connection = pymysql.connect(
            host="localhost",
            user="root",
            password="@123456789",
            database="inventory_system",
            autocommit=True
        )
        cursor = connection.cursor()
        return cursor, connection
    except Exception as e:
        messagebox.showerror("Database Error", f"Connection Failed:\n{e}")
        return None, None

def tax_window():
    def save_tax():
        value = tax_count.get()
        cursor, connection = connect_database()
        if not cursor or not connection:
            return
        cursor.execute('USE inventory_system')
        cursor.execute('CREATE TABLE IF NOT EXISTS tax_table (id INT PRIMARY KEY, tax DECIMAL(5,2))')
        cursor.execute('SELECT id FROM tax_table WHERE id=1')
        if cursor.fetchone():
            cursor.execute('UPDATE tax_table SET tax=%s WHERE id=1', (value,))
        else:
            cursor.execute('INSERT INTO tax_table (id, tax) VALUES (1, %s)', (value,))
        connection.commit()
        messagebox.showinfo('Success', f'Tax is set to {value}% and saved successfully.', parent=tax_root)

    tax_root = Toplevel()
    tax_root.title('Tax Window')
    tax_root.geometry('300x200')
    tax_root.grab_set()

    tax_percentage = Label(tax_root, text='Enter Tax Percentage (%)', font=('arial', 12))
    tax_percentage.pack(pady=10)

    tax_count = Spinbox(tax_root, from_=0, to=100, font=('arial', 12))
    tax_count.pack(pady=10)

    save_button = Button(tax_root, text='Save', font=('arial', 12, 'bold'), bg='#4d636d', fg='white', width=10, command=save_tax)
    save_button.pack(pady=20)

# GUI part
window = Tk()
window.title('Dashboard')
window.geometry('1270x668+0+0')
window.config(bg='white')

bg_Image = PhotoImage(file='inventory.png')

titleLabel = Label(window, image=bg_Image, compound=LEFT, text='Inventory Management System',
                   font=('times new roman', 40, 'bold'), bg='#010c48', fg='white', anchor='w', padx=20)
titleLabel.place(x=0, y=0, relwidth=1)

logoutButton = Button(window, text='Logout', font=('times new roman', 20, 'bold'), fg='#010c48')
logoutButton.place(relx=1.0, x=-10, y=10, anchor='ne')

def update_date_time():
    current_time = datetime.now().strftime("%I:%M:%S %p")
    current_date = datetime.now().strftime("%d-%m-%Y")
    subtitleLabel.config(text=f'Welcome Admin  \t\t Date: {current_date} \t\t Time: {current_time}')
    subtitleLabel.after(1000, update_date_time)

subtitleLabel = Label(window, text='', font=('times new roman', 15), fg='white', bg='gray')
subtitleLabel.place(x=0, y=70, relwidth=1)
update_date_time()

# Side menu
leftFrame = Frame(window)
leftFrame.place(x=0, y=102, width=200, height=620)

logoImage = PhotoImage(file='checklist.png')
ImageLabel = Label(leftFrame, image=logoImage)
ImageLabel.pack()

menuLabel = Label(leftFrame, text='Menu', font=('times new roman', 20, 'bold'), bg='#009688')
menuLabel.pack(fill=X)

employee_icon = PhotoImage(file='owner.png')
employee_button = Button(leftFrame, image=employee_icon, compound=LEFT, text='Employee', font=('times new roman', 20, 'bold'),
                         padx=10, anchor='w', command=lambda: employee_form(window))
employee_button.pack(fill=X)

supplier_icon = PhotoImage(file='suppliers.png')
supplier_button = Button(leftFrame, image=supplier_icon, compound=LEFT, text='Supplier', font=('times new roman', 20, 'bold'),
                         padx=10, anchor='w', command=lambda: supplier_form(window))
supplier_button.pack(fill=X)

category_icon = PhotoImage(file='categories.png')
category_button = Button(leftFrame, image=category_icon, compound=LEFT, text='Categories', font=('times new roman', 20, 'bold'),
                         padx=10, anchor='w', command=lambda: category_form(window))
category_button.pack(fill=X)

products_icon = PhotoImage(file='product.png')
products_button = Button(leftFrame, image=products_icon, compound=LEFT, text='Products', font=('times new roman', 20, 'bold'),
                         padx=10, anchor='w', command=lambda: product_form(window))
products_button.pack(fill=X)

sales_icon = PhotoImage(file='sales1.png')
sales_button = Button(leftFrame, image=sales_icon, compound=LEFT, text='Sales', font=('times new roman', 20, 'bold'),
                      padx=10, anchor='w',command=lambda:sales_form(window))
sales_button.pack(fill=X)

taxes_icon = PhotoImage(file='taxes.png')
taxes_button = Button(leftFrame, image=taxes_icon, compound=LEFT, text='Tax', font=('times new roman', 20, 'bold'),
                      padx=10, anchor='w', command=tax_window)
taxes_button.pack(fill=X)

exit_icon = PhotoImage(file='logout.png')
exit_button = Button(leftFrame, image=exit_icon, compound=LEFT, text='Exit', font=('times new roman', 20, 'bold'),
                     padx=10, anchor='w', command=lambda: exit_app(window))
exit_button.pack(fill=X, ipady=10)

# Dashboard Info Boxes
def create_info_box(parent, x, y, icon, bg, title, variable):
    frame = Frame(parent, bg=bg, bd=3, relief=RIDGE)
    frame.place(x=x, y=y, height=170, width=280)

    icon_label = Label(frame, image=icon, bg=bg)
    icon_label.pack(pady=10)

    text_label = Label(frame, text=title, bg=bg, fg='white', font=('times new roman', 15, 'bold'))
    text_label.pack()

    count_label = Label(frame, textvariable=variable, bg=bg, fg='white', font=('times new roman', 30, 'bold'))
    count_label.pack()

# Define variables
emp_count_var = StringVar(value='0')
sup_count_var = StringVar(value='0')
cat_count_var = StringVar(value='0')
product_count_var = StringVar(value='0')
sales_count_var = StringVar(value='0')

# Info Boxes
total_emp_icon = PhotoImage(file='employee.png')
create_info_box(window, 400, 125, total_emp_icon, 'dimgray', 'Total Employees', emp_count_var)

total_sup_icon = PhotoImage(file='supplier.png')
create_info_box(window, 800, 125, total_sup_icon, 'indigo', 'Total Suppliers', sup_count_var)

total_cat_icon = PhotoImage(file='total_categ.png')
create_info_box(window, 400, 310, total_cat_icon, 'green', 'Total Categories', cat_count_var)

total_product_icon = PhotoImage(file='products.png')
create_info_box(window, 800, 310, total_product_icon, 'deeppink', 'Total Products', product_count_var)

total_sales_icon = PhotoImage(file='sales.png')
create_info_box(window, 600, 495, total_sales_icon, 'orangered', 'Total Sales', sales_count_var)

# Update dashboard count from DB
def update_dashboard_counts():
    cursor, connection = connect_database()
    if not cursor or not connection:
        return
    try:
        cursor.execute("SELECT COUNT(*) FROM employee_data")
        emp_count_var.set(str(cursor.fetchone()[0]))

        cursor.execute("SELECT COUNT(*) FROM supplier_data")
        sup_count_var.set(str(cursor.fetchone()[0]))

        cursor.execute("SELECT COUNT(*) FROM category_data")
        cat_count_var.set(str(cursor.fetchone()[0]))

        cursor.execute("SELECT COUNT(*) FROM product_data")
        product_count_var.set(str(cursor.fetchone()[0]))

        cursor.execute("SELECT COUNT(*) FROM sales_data")
        sales_count_var.set(str(cursor.fetchone()[0]))

    except Exception as e:
        messagebox.showerror("Dashboard Error", f"Failed to fetch dashboard data\n{e}")

# Call once on load
update_dashboard_counts()

window.mainloop()