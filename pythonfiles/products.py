from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from employees import connect_database


def show_all(treeview,search_combobox,search_entry):
    treeview_data(treeview)
    search_combobox.set('Search By')
    search_entry.delete(0,END)


def search_product(search_combobox,search_entry,treeview):
    if search_combobox.get()=='Search By':
        messagebox.showwarning('Warning',' please select an option' )
    elif search_entry.get()=='':
        messagebox.showwarning('Warning',' please eter the value to search' )
    else:
        cursor,connection=connect_database()
        if not cursor or not connection:
            return
        cursor.execute('use inventory_system')
        cursor.execute(f'SELECT * from  product_data WHERE {search_combobox.get()}= %s',search_entry.get())
        records=cursor.fetchall()

        if len(records)==0:
            messagebox.showerror('Error','NO records found')
            return
        treeview.delete(*treeview.get_children())
        for record in records:
            treeview.insert('', END, values=record)
    











def clear_fields(category_combobox,supplier_combobox,name_entry,price_entry,quantity_entry,status_combobox,treeview,Discount_spinbox):
    treeview.selection_remove(treeview.selection())
    category_combobox.set('Select')
    supplier_combobox.set('Select')
    name_entry.delete(0,END)
    price_entry.delete(0,END)
    quantity_entry.delete(0,END)
    status_combobox.set('Select Status')
    Discount_spinbox.delete(0,END)
    Discount_spinbox.insert(0,0)
    

    





def delete_product(treeview,category_combobox,supplier_combobox,name_entry,price_entry,Discount_spinbox,quantity_entry,status_combobox):
    index=treeview.selection()
    dict=treeview.item(index)
    content=dict['values']
    ID=content[0]
    if not index:
        messagebox.showerror('Error','No row is selected')
        return
    ans=messagebox.askyesno('confirm','Do you really Want to Delete ?')
    if ans:
        cursor,connection=connect_database()
        if not cursor or not connection:
            return
        try:
            
            cursor.execute('use inventory_system')
            cursor.execute('DELETE FROM product_data WHERE ID=%s',ID)
            connection.commit()
            treeview_data(treeview)
            messagebox.showinfo('Info','Record is deleted')
            clear_fields(category_combobox,supplier_combobox,name_entry,price_entry,quantity_entry,Discount_spinbox,status_combobox,treeview)
        except Exception as e:
            messagebox.showerror('Error',f'Error due to {e}')
        finally:
            cursor.close()
            connection.close()






def update_product(category, supplier, name, price, quantity, status, treeview):
    index = treeview.selection()
    if not index:
        messagebox.showerror('Error', 'No row is selected')
        return

    dict = treeview.item(index)
    content = dict['values']
    ID = content[0]

    # Convert types safely
    try:
        price = float(price)
    except ValueError:
        messagebox.showerror('Error', 'Invalid price')
        return

    try:
        quantity = int(quantity)
    except ValueError:
        messagebox.showerror('Error', 'Invalid quantity')
        return

    cursor, connection = connect_database()
    if not cursor or not connection:
        return

    try:
        cursor.execute('USE inventory_system')
        cursor.execute('SELECT * FROM product_data WHERE ID=%s', (ID,))
        current_data = cursor.fetchone()

        if not current_data:
            messagebox.showerror('Error', 'Product not found in database')
            return

        # Build current and new data tuples for comparison
        current_data = current_data[1:]  # Skip ID
        current_data = (
            current_data[0],  # category
            current_data[1],  # supplier
            current_data[2],  # name
            float(current_data[3]),  # price
            int(current_data[4]),  # quantity
            current_data[5]  # status
        )

        new_data = (category, supplier, name, price, quantity, status)

        if current_data == new_data:
            messagebox.showinfo('Info', 'No changes detected')
            return

        # Perform update
        cursor.execute('''
            UPDATE product_data 
            SET category=%s, supplier=%s, name=%s, price=%s, quantity=%s, status=%s 
            WHERE ID=%s
        ''', (category, supplier, name, price, quantity, status, ID))
        connection.commit()

        messagebox.showinfo('Info', 'Data is updated')
        treeview_data(treeview)

    except Exception as e:
        messagebox.showerror('Error', f'Error due to {e}')

    finally:
        cursor.close()
        connection.close()





#def select_data(event,treeview,category_combobox,supplier_combobox,name_entry,price_entry,quantity_entry,status_combobox,Discount_spinbox): 
def select_data(event, treeview, category_combobox, supplier_combobox, name_entry, price_entry, quantity_entry, status_combobox, Discount_spinbox):
    index = treeview.selection()
    dict = treeview.item(index)
    content = dict['values']

    # Clear existing values in the entries
    name_entry.delete(0, END)
    price_entry.delete(0, END)
    Discount_spinbox.delete(0, END)
    quantity_entry.delete(0, END)

    # Set values into the entry fields and comboboxes
    category_combobox.set(content[1])  # Category
    supplier_combobox.set(content[2])  # Supplier
    name_entry.insert(0, content[3])  # Name
    price_entry.insert(0, content[4])  # Price
    Discount_spinbox.insert(0, content[7])  # Discount (corrected index)
    quantity_entry.insert(0, content[5])  # Quantity
    status_combobox.set(content[6])  # Status


  




def treeview_data(treeview):
    cursor, connection = connect_database()
    if not cursor or not connection:
        return
    try:
        cursor.execute('use inventory_system')
        cursor.execute('SELECT * FROM product_data')
        records = cursor.fetchall()
        treeview.delete(*treeview.get_children())
        for record in records:
            
            treeview.insert('', END, values=record)     
    except Exception as e:
        messagebox.showerror('Error', f'Error due to {e}')
    finally:
        cursor.close()
        connection.close()

     
     


def fetch_supplier_category(category_combobox, supplier_combobox):
    category_option = []
    supplier_option = []
    cursor, connection = connect_database()
    if not cursor or not connection:
        return
    cursor.execute('use inventory_system')
    cursor.execute('SELECT name FROM category_data')
    names = cursor.fetchall()
    if len(names) > 0:
        category_combobox.set('Select')
        for name in names:
            category_option.append(name[0])  # <- Sirf ek baar append
        category_combobox.config(values=category_option)

    cursor.execute('SELECT name FROM supplier_data')
    names = cursor.fetchall()
    if len(names) > 0:
        supplier_combobox.set('Select')
        for name in names:
            supplier_option.append(name[0])
        supplier_combobox.config(values=supplier_option)
                    







def add_product(category, supplier, name, price,Discount, quantity, status, treeview):
    if category == 'Empty':
        messagebox.showerror('Error', 'Please add category')
    elif supplier == 'Empty':
        messagebox.showerror('Error', 'Please add supplier')
    elif category == 'Select' or supplier == 'Select' or name == '' or price == '' or quantity == '' or status == 'Select Status':
        messagebox.showerror('Error', 'All fields are required')
    else:
        cursor, connection = connect_database()
        if not cursor or not connection:
            return
        cursor.execute('use inventory_system')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS product_data (
                id INT AUTO_INCREMENT PRIMARY KEY,
                category VARCHAR(100),
                supplier VARCHAR(100),
                name VARCHAR(100),
                price DECIMAL(10, 2),
                quantity INT,
                status VARCHAR(50),
                Discount INT,
                 Discounted_price FLOAT
      
            )
        ''')


        cursor.execute('SELECT *from product_data WHERE category=%s AND supplier=%s AND name=%s',(category,supplier,name))
        existing_product=cursor.fetchone()
        if existing_product:
            messagebox.showerror('Error','product already exists')
            return
        cursor.execute('SELECT id FROM product_data ORDER BY id')
        ids = cursor.fetchall()
        ids = [id_[0] for id_ in ids]

        new_id = 1
        for i in range(1, len(ids) + 2):
            if i not in ids:
                new_id = i
                break



    Discounted_price = round(float(price) * (1 - int(Discount) / 100), 2)
    cursor.execute('''
        INSERT INTO product_data 
        (id, category, supplier, name, price, quantity, status, Discount, Discounted_price)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    ''', (new_id, category, supplier, name, price, quantity, status, Discount, Discounted_price))
    connection.commit()
    messagebox.showinfo('Success', 'Data is inserted successfully')
    treeview_data(treeview)



















def product_form(window):
    product_frame = Frame(window, bg='white')
    product_frame.place(x=0, y=0, relwidth=1, relheight=1)

    global back_image
    back_image = PhotoImage(file='arrow.png')
    back_button = Button(product_frame, image=back_image, bd=0, cursor='hand2', bg='white',
                         command=lambda: product_frame.place_forget())
    back_button.place(x=10, y=5)

    # Left Frame
    left_frame = Frame(product_frame, bg='white', bd=2, relief=RIDGE)
    left_frame.place(relx=0.02, rely=0.05, relwidth=0.45, relheight=0.9)

    heading_label = Label(left_frame, text='Manage Products Details', font=('times new roman', 20, 'bold'),
                          bg='#0f4d7d', fg='white')
    heading_label.pack(fill=X)

    content_frame = Frame(left_frame, bg='white')
    content_frame.pack(fill=BOTH, expand=True, padx=20, pady=20)

    Label(content_frame, text='Category', font=('times new roman', 14, 'bold'), bg='white').grid(row=0, column=0, sticky='w', pady=20)
    category_combobox = ttk.Combobox(content_frame, font=('times new roman', 14, 'bold'), width=23, state='readonly')
    category_combobox.grid(row=0, column=1, pady=20, padx=10)
    category_combobox.set('Empty')



    Label(content_frame, text='Supplier', font=('times new roman', 14, 'bold'), bg='white').grid(row=1, column=0, sticky='w', pady=20)
    supplier_combobox = ttk.Combobox(content_frame, font=('times new roman', 14, 'bold'), width=23, state='readonly')
    supplier_combobox.grid(row=1, column=1, pady=20, padx=10)
    supplier_combobox.set('Empty')

    Label(content_frame, text='Name', font=('times new roman', 14, 'bold'), bg='white').grid(row=2, column=0, sticky='w', pady=20)
    name_entry = Entry(content_frame, font=('times new roman', 14, 'bold'), bg='lightyellow', width=25)
    name_entry.grid(row=2, column=1, pady=20, padx=10)

    Label(content_frame, text='Price', font=('times new roman', 14, 'bold'), bg='white').grid(row=3, column=0, sticky='w', pady=20)
    price_entry = Entry(content_frame, font=('times new roman', 14, 'bold'), bg='lightyellow', width=25)
    price_entry.grid(row=3, column=1, pady=20, padx=10)

    discount_label = Label(content_frame, text='Discount(%)', font=('times new roman', 14, 'bold'), bg='white')
    discount_label.grid(row=5, column=0, sticky='w', pady=20)

    Discount_spinbox = Spinbox(content_frame, from_=0, to=100, font=('times new roman', 14, 'bold'), width=23)
    Discount_spinbox.grid(row=5, column=1, pady=20)















    Label(content_frame, text='Quantity', font=('times new roman', 14, 'bold'), bg='white').grid(row=6, column=0, sticky='w', pady=20)
    quantity_entry = Entry(content_frame, font=('times new roman', 14, 'bold'), bg='lightyellow', width=25)
    quantity_entry.grid(row=6, column=1, pady=20, padx=10)

    Label(content_frame, text='Status', font=('times new roman', 14, 'bold'), bg='white').grid(row=7, column=0, sticky='w', pady=20)
    status_combobox = ttk.Combobox(content_frame, values=('Active', 'Inactive'), font=('times new roman', 14, 'bold'), width=23, state='readonly')
    status_combobox.grid(row=7, column=1, pady=20, padx=10)
    status_combobox.set('Select Status')

    # Buttons Frame
    button_frame = Frame(content_frame, bg='white')
    button_frame.grid(row=8, column=0, columnspan=2, pady=60,padx=30)

    btn_style = {'font': ('times new roman', 14), 'width': 10, 'cursor': 'hand2', 'fg': 'white', 'bg': '#0f4d7d'}

    Button(button_frame, text='Add', **btn_style,
           command=lambda:
           add_product(category_combobox.get(),supplier_combobox.get(),name_entry.get(),price_entry.get(),Discount_spinbox.get(),quantity_entry.get(),status_combobox.get(),treeview)).grid(row=0, column=0, padx=5)
    Button(button_frame, text='Update', **btn_style,
       command=lambda: update_product(
           category_combobox.get(),
           supplier_combobox.get(),
           name_entry.get(),
           price_entry.get(),
           quantity_entry.get(),
           status_combobox.get(),
           treeview
       )).grid(row=0, column=1, padx=5)


    Button(button_frame, text='Delete', **btn_style,
           command=lambda:delete_product(treeview,category_combobox,supplier_combobox,name_entry,price_entry,Discount_spinbox,quantity_entry,status_combobox)).grid(row=0, column=2, padx=5)
    Button(button_frame, text='Clear', **btn_style,
           command=lambda:clear_fields(category_combobox,supplier_combobox,name_entry,price_entry,quantity_entry,status_combobox,treeview,Discount_spinbox)).grid(row=0, column=3, padx=5)

    # Right Frame
    right_frame = Frame(product_frame, bg='white', bd=2, relief=RIDGE)
    right_frame.place(relx=0.5, rely=0.05, relwidth=0.48, relheight=0.9)

    search_frame = LabelFrame(right_frame, text='Search Product', font=('times new roman', 14, 'bold'), bg='white', bd=2, relief=RIDGE)
    search_frame.place(x=10, y=10, relwidth=0.95, height=80)

    search_combobox = ttk.Combobox(search_frame, values=('Category', 'Name', 'Status', 'Supplier'), state='readonly',
                                   width=12, font=('times new roman', 14))
    search_combobox.grid(row=0, column=0, padx=15, pady=20)
    search_combobox.set('Search By')

    search_entry = Entry(search_frame, font=('times new roman', 14), bg='lightyellow', width=15)
    search_entry.grid(row=0, column=1, padx=15, pady=20)

    Button(search_frame, text='Search', font=('times new roman', 14), width=10, bg='#0f4d7d', fg='white',
           command=lambda:search_product(search_combobox,search_entry,treeview) ).grid(row=0, column=2, padx=15)
    Button(search_frame, text='Show All', font=('times new roman', 14), width=10, bg='#0f4d7d', fg='white',command=lambda:
           show_all(treeview,search_combobox,search_entry)).grid(row=0, column=3, padx=15)

    treeview_frame = Frame(right_frame, bg='white')
    treeview_frame.place(x=10, y=100, relwidth=0.95, relheight=0.8)

    treeview_frame = Frame(right_frame, bg='white')
    treeview_frame.place(x=10, y=100, relwidth=0.95, relheight=0.8)

# Scrollbars
    scroll_y = Scrollbar(treeview_frame, orient=VERTICAL)
    scroll_x = Scrollbar(treeview_frame, orient=HORIZONTAL)
    scroll_y.pack(side=RIGHT, fill=Y)
    scroll_x.pack(side=BOTTOM, fill=X)

    # Treeview
    treeview = ttk.Treeview(
        treeview_frame,
        columns=('ID', 'Category', 'Supplier', 'Name', 'Price', 'Quantity','Status','Discount', 'Discounted_price'),
        show='headings',
        yscrollcommand=scroll_y.set,
        xscrollcommand=scroll_x.set
    )
    treeview.pack(fill=BOTH, expand=True)
    scroll_y.config(command=treeview.yview)
    scroll_x.config(command=treeview.xview)

    # Headings
    treeview.heading('ID', text='ID')
    treeview.heading('Category', text='Category')
    treeview.heading('Supplier', text='Supplier')
    treeview.heading('Name', text='Name')
    treeview.heading('Price', text='Price')
    treeview.heading('Discount', text='Discount')
    treeview.heading('Discounted_price', text='Discounted Price')
    treeview.heading('Quantity', text='Quantity')
    treeview.heading('Status', text='Status')

    # Columns Width & Alignment
    treeview.column('ID', width=50, anchor='center')
    treeview.column('Category', width=100, anchor='center')
    treeview.column('Supplier', width=150, anchor='center')
    treeview.column('Name', width=140, anchor='center')
    treeview.column('Price', width=200, anchor='center')
    treeview.column('Discount', width=100, anchor='center')
    treeview.column('Discounted_price', width=150, anchor='center')
    treeview.column('Quantity', width=100, anchor='center')
    treeview.column('Status', width=150, anchor='center')

    # Data loading & binding
    fetch_supplier_category(category_combobox, supplier_combobox)
    treeview_data(treeview)
    treeview.bind('<ButtonRelease-1>', lambda event: select_data(
        event, treeview, category_combobox, supplier_combobox, name_entry, price_entry, quantity_entry, status_combobox, Discount_spinbox                                                                                                                                  
    ))






    ######



