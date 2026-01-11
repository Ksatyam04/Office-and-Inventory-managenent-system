from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from employees import connect_database


from tkinter import messagebox

def delete_category(treeview, Id_entry, category_name, description_text):
    index = treeview.selection()

    if not index:
        messagebox.showerror('Error', 'No row is selected')
        return

    content = treeview.item(index)
    row = content['values']

    if not row:
        messagebox.showerror('Error', 'Selected row has no data')
        return

    id = row[0]  # Assuming first column is ID

    cursor, connection = connect_database()
    if not cursor or not connection:
        return

    try:
        cursor.execute('USE inventory_system')
        cursor.execute('DELETE FROM category_data WHERE Id=%s', (id,))
        connection.commit()
        treeview_data(treeview)
        clear(Id_entry, category_name, description_text)  # Clear form after delete
        messagebox.showinfo('Info', 'Record is deleted')
    except Exception as e:
        messagebox.showerror('Error', f'Error due to {e}')
    finally:
        cursor.close()
        connection.close()

     
def select_data(event,category_name,Id_entry,description_text,treeview):
    index=treeview.selection()
    content=treeview.item(index)
    actual_content=content['values']
    Id_entry.delete(0,END)
    category_name.delete(0,END)
    description_text.delete(1.0,END)


    Id_entry.insert(0,actual_content[0])
    category_name.insert(0,actual_content[1])
    description_text.insert(1.0,actual_content[2])







def clear(Id_entry,category_name,description_text):
     Id_entry.delete(0,END)
     category_name.delete(0,END)
     description_text.delete('1.0',END)





def treeview_data(treeview):
    cursor,connection=connect_database()
    if not cursor or not connection:
        return
    try:
       cursor.execute('use inventory_system')
       cursor.execute ('select * from category_data')
       records=cursor.fetchall()
       treeview.delete(* treeview.get_children())
       for record in records:
              treeview.insert('',END,values=record)
    except Exception as e:
           messagebox.showerror('Error','Error due to {e}')
    finally:
           cursor.close()
           connection.close()











def add_category(Id, name, description, treeview):
    if Id == '' or name == '' or description == '':
        messagebox.showerror('Error', 'All fields are required')
    else:
        cursor, connection = connect_database()
        if not cursor or not connection:
            return
        try:
            cursor.execute('USE inventory_system')

            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS category_data (
                    Id INT PRIMARY KEY,
                    name VARCHAR(100),
                    description TEXT
                )
            ''')

    
            cursor.execute('SELECT * FROM category_data WHERE Id = %s', (Id))
            if cursor.fetchone():
                messagebox.showerror('Error', 'Id already exists')
                return

            cursor.execute('INSERT INTO category_data VALUES (%s, %s, %s)', (Id, name, description))
            connection.commit()
            messagebox.showinfo('Success', 'Data is inserted')
            treeview_data(treeview)
        except Exception as e:
            messagebox.showerror('Error', f'Error due to {e}')
        finally:
            cursor.close()
            connection.close()



             









def category_form(window):
    category_frame = Frame(window, bg='white')
    category_frame.place(x=0, y=0, relwidth=1, relheight=1)

    # Load images
    global back_image, logo
    back_image = PhotoImage(file='arrow.png')
    logo = PhotoImage(file='cate.png')

    # Heading
    heading_label = Label(category_frame, text='Manage Category Details', font=('times new roman', 20, 'bold'),
                          bg='#0f4d7d', fg='white')
    heading_label.place(x=0, y=0, relwidth=1, height=50)

    # Back Button
    back_button = Button(category_frame, image=back_image, bd=0, cursor='hand2', bg='white',
                         command=lambda: category_frame.place_forget())
    back_button.place(x=10, y=60)

    # Logo Image
    label = Label(category_frame, image=logo, bg='white')
    label.place(relx=0.05, rely=0.2, relwidth=0.4)

# Right Form Fields
    details_frame = Frame(category_frame, bg='white')
    details_frame.place(relx=0.52, rely=0.12)

    Label(details_frame, text='Id', font=('times new roman', 14, 'bold'), bg='white')\
        .grid(row=0, column=0, padx=20, pady=15, sticky='w')
    Id_entry = Entry(details_frame, font=('times new roman', 14), bg='lightyellow', width=30)
    Id_entry.grid(row=0, column=1, pady=15, sticky='w')

    Label(details_frame, text='Category Name', font=('times new roman', 14, 'bold'), bg='white')\
        .grid(row=1, column=0, padx=20, pady=15, sticky='w')
    category_name = Entry(details_frame, font=('times new roman', 14), bg='lightyellow', width=30)
    category_name.grid(row=1, column=1, pady=15, sticky='w')

    Label(details_frame, text='Description', font=('times new roman', 14, 'bold'), bg='white')\
        .grid(row=2, column=0, padx=20, pady=15, sticky='nw')
    description_text = Text(details_frame, font=('times new roman', 14), bg='lightyellow', width=30, height=5)
    description_text.grid(row=2, column=1, pady=15, sticky='w')

    # Buttons Frame
    button_frame = Frame(category_frame, bg='white')
    button_frame.place(relx=0.58, rely=0.49)


    btn_style = {'font': ('times new roman', 15), 'width': 10, 'cursor': 'hand2', 'fg': 'white', 'bg': '#0f4d7d'}
    Button(button_frame, text='Add', **btn_style,
           command=lambda :add_category(Id_entry.get(),category_name.get(),description_text.get(1.0,END).strip(),treeview)).grid(row=0, column=0, padx=8)
    Button(button_frame, text='Delete', **btn_style,
           command=lambda:delete_category(treeview,Id_entry, category_name, description_text)).grid(row=0, column=1, padx=8)
    Button(button_frame, text='Clear', **btn_style,
           command=lambda:clear(Id_entry,category_name,description_text)).grid(row=0, column=2, padx=8)



    # Treeview (Table) Frame
    tree_frame = Frame(category_frame, bg='white')
    tree_frame.place(relx=0.51, rely=0.57, relwidth=0.45, relheight=0.4)

    scroll_y = Scrollbar(tree_frame, orient=VERTICAL)
    scroll_x = Scrollbar(tree_frame, orient=HORIZONTAL)

    treeview = ttk.Treeview(tree_frame, columns=('Id', 'Name', 'Description'), show='headings',
                            yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

    scroll_y.pack(side=RIGHT, fill=Y)
    scroll_x.pack(side=BOTTOM, fill=X)
    scroll_y.config(command=treeview.yview)
    scroll_x.config(command=treeview.xview)
    treeview.pack(fill=BOTH, expand=1)

    treeview.heading('Id', text='Id', anchor='center')
    treeview.heading('Name', text='Category Name', anchor='center')
    treeview.heading('Description', text='Description', anchor='center')

    treeview.column('Id', width=80, anchor='center')
    treeview.column('Name', width=140, anchor='center')
    treeview.column('Description', width=300, anchor='center')



    treeview.pack(fill=BOTH, expand=1)

    treeview_data(treeview)
    treeview.bind('<ButtonRelease-1>',lambda event :select_data(event,category_name,Id_entry,description_text,treeview))
    
   #treeview.bind('<ButtonRelease-1>',lambda event :select_data(event,Id_entry,category_name, description_text,treeview))






     