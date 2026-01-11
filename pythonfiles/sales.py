from tkinter import *
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from employees import connect_database  # Reuse your DB connector

def create_sales_table():
    cursor, connection = connect_database()
    if cursor and connection:
        cursor.execute('USE inventory_system')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sales_data (
                id INT AUTO_INCREMENT PRIMARY KEY,
                invoice_no VARCHAR(20),
                date DATE,
                customer_name VARCHAR(100),
                total_amount DECIMAL(10,2),
                payment_mode VARCHAR(50)
            )
        ''')
        connection.commit()
        cursor.close()
        connection.close()

def insert_sale(invoice_no, date, customer_name, amount, payment_mode, treeview):
    if not all([invoice_no, date, customer_name, amount, payment_mode]):
        messagebox.showerror('Error', 'All fields are required')
        return
    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror('Error', 'Amount must be numeric')
        return

    cursor, connection = connect_database()
    if not cursor or not connection:
        return
    try:
        cursor.execute('USE inventory_system')
        cursor.execute('INSERT INTO sales_data (invoice_no, date, customer_name, total_amount, payment_mode) VALUES (%s, %s, %s, %s, %s)',
                       (invoice_no, date, customer_name, amount, payment_mode))
        connection.commit()
        messagebox.showinfo('Success', 'Sale added successfully')
        refresh_sales_data(treeview)
    except Exception as e:
        messagebox.showerror('Error', f'Error: {e}')
    finally:
        cursor.close()
        connection.close()

def refresh_sales_data(treeview):
    cursor, connection = connect_database()
    if not cursor or not connection:
        return
    try:
        cursor.execute('USE inventory_system')
        cursor.execute('SELECT invoice_no, date, customer_name, total_amount, payment_mode FROM sales_data')
        rows = cursor.fetchall()
        treeview.delete(*treeview.get_children())
        for row in rows:
            treeview.insert('', END, values=row)
    except Exception as e:
        messagebox.showerror('Error', f'Error: {e}')
    finally:
        cursor.close()
        connection.close()

def search_sale(invoice, treeview):
    if not invoice:
        messagebox.showerror('Error', 'Please enter invoice number')
        return
    cursor, connection = connect_database()
    if not cursor or not connection:
        return
    try:
        cursor.execute('USE inventory_system')
        cursor.execute('SELECT invoice_no, date, customer_name, total_amount, payment_mode FROM sales_data WHERE invoice_no=%s', (invoice,))
        row = cursor.fetchone()
        if not row:
            messagebox.showerror('Not Found', 'No record found')
        else:
            treeview.delete(*treeview.get_children())
            treeview.insert('', END, values=row)
    except Exception as e:
        messagebox.showerror('Error', f'Error: {e}')
    finally:
        cursor.close()
        connection.close()

def delete_sale(invoice, treeview):
    if not invoice:
        messagebox.showerror('Error', 'Please select a row first')
        return
    cursor, connection = connect_database()
    if not cursor or not connection:
        return
    try:
        cursor.execute('USE inventory_system')
        cursor.execute('DELETE FROM sales_data WHERE invoice_no=%s', (invoice,))
        connection.commit()
        messagebox.showinfo('Deleted', 'Record deleted successfully')
        refresh_sales_data(treeview)
    except Exception as e:
        messagebox.showerror('Error', f'Error: {e}')
    finally:
        cursor.close()
        connection.close()

def sales_form(window):
    create_sales_table()
    sales_frame = Frame(window, bg='white')
    sales_frame.place(x=0, y=0, relwidth=1, relheight=1)

    global back_sales_icon
    back_sales_icon = PhotoImage(file='arrow.png')

    Label(sales_frame, text='Manage Sales Details', font=('times new roman', 20, 'bold'),
          bg='#0f4d7d', fg='white').place(x=0, y=0, relwidth=1, height=50)

    Button(sales_frame, image=back_sales_icon, bd=0, bg='white',
           command=lambda: sales_frame.place_forget()).place(x=10, y=60)

    # Left form
    form_frame = Frame(sales_frame, bg='white')
    form_frame.place(relx=0.02, rely=0.15, relwidth=0.45, relheight=0.8)

    Label(form_frame, text='Invoice No.', font=('times new roman', 16), bg='white').grid(row=0, column=0, padx=10, pady=10, sticky='w')
    invoice_entry = Entry(form_frame, font=('times new roman', 16), bg='lightyellow')
    invoice_entry.grid(row=0, column=1, pady=10)

    Label(form_frame, text='Date', font=('times new roman', 16), bg='white').grid(row=1, column=0, padx=10, pady=10, sticky='w')
    date_entry = DateEntry(form_frame, font=('times new roman', 16), bg='lightyellow', width=18)
    date_entry.grid(row=1, column=1, pady=10)

    Label(form_frame, text='Customer Name', font=('times new roman', 16), bg='white').grid(row=2, column=0, padx=10, pady=10, sticky='w')
    customer_entry = Entry(form_frame, font=('times new roman', 16), bg='lightyellow')
    customer_entry.grid(row=2, column=1, pady=10)

    Label(form_frame, text='Amount', font=('times new roman', 16), bg='white').grid(row=3, column=0, padx=10, pady=10, sticky='w')
    amount_entry = Entry(form_frame, font=('times new roman', 16), bg='lightyellow')
    amount_entry.grid(row=3, column=1, pady=10)

    Label(form_frame, text='Payment Mode', font=('times new roman', 16), bg='white').grid(row=4, column=0, padx=10, pady=10, sticky='w')
    payment_entry = Entry(form_frame, font=('times new roman', 16), bg='lightyellow')
    payment_entry.grid(row=4, column=1, pady=10)

    btn_frame = Frame(form_frame, bg='white')
    btn_frame.grid(row=5, column=0, columnspan=2, pady=30)

    Button(btn_frame, text='Add', width=10, bg='#0f4d7d', fg='white',
           command=lambda: insert_sale(invoice_entry.get(), date_entry.get(), customer_entry.get(),
                                       amount_entry.get(), payment_entry.get(), sales_tree)).grid(row=0, column=0, padx=5)
    Button(btn_frame, text='Delete', width=10, bg='#0f4d7d', fg='white',
           command=lambda: delete_sale(invoice_entry.get(), sales_tree)).grid(row=0, column=1, padx=5)
    Button(btn_frame, text='Show All', width=10, bg='#0f4d7d', fg='white',
           command=lambda: refresh_sales_data(sales_tree)).grid(row=0, column=2, padx=5)

    # Right side - Treeview
    view_frame = Frame(sales_frame, bg='white')
    view_frame.place(relx=0.5, rely=0.15, relwidth=0.48, relheight=0.8)

    search_frame = Frame(view_frame, bg='white')
    search_frame.pack(pady=10)

    search_entry = Entry(search_frame, font=('times new roman', 14), bg='lightyellow', width=15)
    search_entry.grid(row=0, column=0, padx=5)

    Button(search_frame, text='Search', width=10, bg='#0f4d7d', fg='white',
           command=lambda: search_sale(search_entry.get(), sales_tree)).grid(row=0, column=1, padx=5)

    tree_frame = Frame(view_frame)
    tree_frame.pack(fill=BOTH, expand=1, padx=10, pady=10)

    scroll_y = Scrollbar(tree_frame, orient=VERTICAL)
    scroll_x = Scrollbar(tree_frame, orient=HORIZONTAL)

    sales_tree = ttk.Treeview(tree_frame,
                              columns=('invoice', 'date', 'customer', 'amount', 'payment'),
                              show='headings',
                              yscrollcommand=scroll_y.set,
                              xscrollcommand=scroll_x.set)

    scroll_y.pack(side=RIGHT, fill=Y)
    scroll_x.pack(side=BOTTOM, fill=X)
    scroll_y.config(command=sales_tree.yview)
    scroll_x.config(command=sales_tree.xview)

    for col in ['invoice', 'date', 'customer', 'amount', 'payment']:
        sales_tree.heading(col, text=col.replace('_', ' ').title(), anchor='center')
        sales_tree.column(col, anchor='center')

    sales_tree.pack(fill=BOTH, expand=1)

    refresh_sales_data(sales_tree)