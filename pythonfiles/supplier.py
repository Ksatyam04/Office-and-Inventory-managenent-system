from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from employees import connect_database



def delete_supplier(invoice,treeview):
    index=treeview.selection()
    if not index:
        messagebox.showerror('Error','No row is selected')
        return
    cursor,connection=connect_database()
    if not cursor or not connection:
        return
    try:
        
       cursor.execute('use inventory_system')
       cursor.execute('DELETE FROM supplier_data WHERE invoice=%s',invoice)
       connection.commit()
       treeview_data(treeview)
       messagebox.showinfo('Info','Record is deleted')
    except Exception as e:
           messagebox.showerror('Error','Error due to {e}')
    finally:
           cursor.close()
           connection.close()


def clear(invoice_entry,name_entry,contact_entry,description_text,treeview):
    invoice_entry.delete(0,END)
    name_entry.delete(0,END)
    contact_entry.delete(0,END)
    description_text.delete(1.0,END)
    treeview.selection_remove(treeview.selection())



def search_supplier(search_value,treeview):
    if search_value=='':
      messagebox.showerror('Error','please enter invoice no.')
    else:
        cursor,connection=connect_database()
    if not cursor or not connection:
        return
    try:
        
       cursor.execute('use inventory_system')
       cursor.execute('SELECT * from supplier_data WHERE invoice=%s',search_value)
       record=cursor.fetchone()
       if not record:
           messagebox.showerror('Error','No record found')
           return
           
       treeview.delete(*treeview.get_children())
       treeview.insert('',END,values=record)
    except Exception as e:
           messagebox.showerror('Error','Error due to {e}')
    finally:
           cursor.close()
           connection.close()

    


def show_all(treeview,search_entry):
    treeview_data(treeview)
    search_entry.delete(0,END)
        
     
    



def update_supplier(invoice,name,contact,description,treeview):
    index=treeview.selection()
    if not index:
        messagebox.showerror('Error','No row is selected')
        return
    cursor,connection=connect_database()
    if not cursor or not connection:
        return
    try:
        
       cursor.execute('use inventory_system')
       cursor.execute('SELECT * from supplier_data WHERE invoice=%s',invoice)
       current_data=cursor.fetchone()
       current_data=current_data[1:]
       new_data=(name,contact,description)
       if current_data==new_data:
              messagebox.showinfo('Info','No changes detected')
              return

       cursor.execute('UPDATE supplier_data SET name=%s,contact=%s,description=%s WHERE invoice=%s',(name,contact,description,invoice))
       connection.commit()
       messagebox.showinfo('Info','Data is updated')
       treeview_data(treeview)
    except Exception as e:
           messagebox.showerror('Error','Error due to {e}')
    finally:
           cursor.close()
           connection.close()







def select_data(event,invoice_entry,name_entry,contact_entry,description_text,treeview):
    index=treeview.selection()
    content=treeview.item(index)
    actual_content=content['values']
    invoice_entry.delete(0,END)
    name_entry.delete(0,END)
    contact_entry.delete(0,END)
    description_text.delete(1.0,END)


    invoice_entry.insert(0,actual_content[0])
    name_entry.insert(0,actual_content[1])
    contact_entry.insert(0,actual_content[2])
    description_text.insert(1.0,actual_content[3])




def treeview_data(treeview):
    cursor,connection=connect_database()
    if not cursor or not connection:
        return
    try:
       cursor.execute('use inventory_system')
       cursor.execute ('select * from supplier_data')
       records=cursor.fetchall()
       treeview.delete(* treeview.get_children())
       for record in records:
              treeview.insert('',END,values=record)
    except Exception as e:
           messagebox.showerror('Error','Error due to {e}')
    finally:
           cursor.close()
           connection.close()

    



def add_supplier(invoice,name,contact,description,treeview):
    if invoice==''or name=='' or contact=='' or description=='':
      messagebox.showerror('Error','All fields are required')
    else:
       cursor,connection=connect_database()
       if not cursor or not connection:
          return
       try:
              cursor.execute('use inventory_system')
              
              # Validate contact number
              if len(contact) != 10 or not contact.isdigit():
                messagebox.showerror('Error', 'Contact number must be a 10-digit numeric value.')
                return

           
              cursor.execute('CREATE TABLE IF NOT EXISTS supplier_data (invoice INT PRIMARY KEY,' \
              'name VARCHAR(100),contact VARCHAR(15),description TEXT)')

              cursor.execute('SELECT *from supplier_data WHERE invoice=%s', invoice)
              if cursor.fetchone():
               messagebox.showerror('Error', '  Invoice no.already exists')
               return
              
              cursor.execute('INSERT INTO supplier_data VALUES(%s,%s,%s,%s)',(invoice,name,contact,description))
              connection.commit()
              messagebox.showinfo('Success','Data is inserted')
              treeview_data(treeview)
       except Exception as e:
           messagebox.showerror('Error','Error due to {e}')
       finally:
           cursor.close()
           connection.close()

    












def supplier_form(window):
    supplier_frame = Frame(window, bg='white')
    supplier_frame.place(x=0, y=0, relwidth=1, relheight=1)

    global back_image
    back_image = PhotoImage(file='arrow.png')

    heading_label = Label(supplier_frame, text='Manage Supplier Details', font=('times new roman', 20, 'bold'),
                          bg='#0f4d7d', fg='white')
    heading_label.place(x=0, y=0, relwidth=1, height=50)

    back_button = Button(supplier_frame, image=back_image, bd=0, cursor='hand2', bg='white',
                         command=lambda: supplier_frame.place_forget())
    back_button.place(x=10, y=60)

    # Left Frame (Form)
    left_frame = Frame(supplier_frame, bg='white')
    left_frame.place(relx=0.02, rely=0.15, relwidth=0.46, relheight=0.8)

    label_font = ('times new roman', 16, 'bold')
    entry_font = ('times new roman', 16)

    Label(left_frame, text='Invoice No.', font=label_font, bg='white').grid(row=0, column=0, padx=20, pady=15, sticky='w')
    invoice_entry = Entry(left_frame, font=entry_font, bg='lightyellow', width=30)
    invoice_entry.grid(row=0, column=1, pady=15, sticky='w')

    Label(left_frame, text='Supplier Name', font=label_font, bg='white').grid(row=1, column=0, padx=20, pady=15, sticky='w')
    name_entry = Entry(left_frame, font=entry_font, bg='lightyellow', width=30)
    name_entry.grid(row=1, column=1, pady=15, sticky='w')

    Label(left_frame, text='Supplier Contact', font=label_font, bg='white').grid(row=2, column=0, padx=20, pady=15, sticky='w')
    contact_entry = Entry(left_frame, font=entry_font, bg='lightyellow', width=30)
    contact_entry.grid(row=2, column=1, pady=15, sticky='w')

    Label(left_frame, text='Description', font=label_font, bg='white').grid(row=3, column=0, padx=20, pady=15, sticky='nw')
    description_text = Text(left_frame, font=entry_font, bg='lightyellow', width=30, height=5)
    description_text.grid(row=3, column=1, pady=15, sticky='w')

    # Button Frame (aligned better)
    button_frame = Frame(left_frame, bg='white')
    button_frame.grid(row=4, column=0, columnspan=2, pady=80)

    btn_style = {'font': ('times new roman', 15), 'width': 10, 'cursor': 'hand2', 'fg': 'white', 'bg': '#0f4d7d'}
    Button(button_frame, text='Add', **btn_style,
           command=lambda: add_supplier(invoice_entry.get(),name_entry.get(),contact_entry.get(),description_text.get(1.0,END).strip(),treeview)).grid(row=0, column=0, padx=8)
    
    Button(button_frame, text='Update', **btn_style,
           command=lambda:update_supplier(invoice_entry.get(),name_entry.get(),contact_entry.get(),description_text.get(1.0,END).strip(),treeview)).grid(row=0, column=1, padx=8)
    
    Button(button_frame, text='Delete', **btn_style,
           command=lambda:delete_supplier(invoice_entry.get(),treeview)).grid(row=0, column=2, padx=8)
    
    
    Button(button_frame, text='Clear', **btn_style,
           command=lambda:clear(invoice_entry,name_entry,contact_entry,description_text,treeview)).grid(row=0, column=3, padx=8)

   

    # Right Frame (slightly bigger than left)
    right_frame = Frame(supplier_frame, bg='white')
    right_frame.place(relx=0.50, rely=0.15, relwidth=0.48, relheight=0.8)

    search_frame = Frame(right_frame, bg='white')
    search_frame.pack(pady=10)

    Label(search_frame, text='Invoice No.', font=label_font, bg='white').grid(row=0, column=0, padx=5)
    search_entry = Entry(search_frame, font=entry_font, bg='lightyellow', width=12)
    search_entry.grid(row=0, column=1, padx=5)

    Button(search_frame, text='Search', font=('times new roman', 14), width=10, cursor='hand2',
           fg='white', bg='#0f4d7d',
           command=lambda:search_supplier(search_entry.get(),treeview)).grid(row=0, column=2, padx=5)
    Button(search_frame, text='Show All', font=('times new roman', 14), width=10, cursor='hand2',
           fg='white', bg='#0f4d7d',
           command=lambda:show_all(treeview,search_entry)).grid(row=0, column=3, padx=5)

    # Treeview Section
    tree_frame = Frame(right_frame, bg='white')
    tree_frame.pack(fill=BOTH, expand=1, padx=10, pady=10)

    scroll_y = Scrollbar(tree_frame, orient=VERTICAL)
    scroll_x = Scrollbar(tree_frame, orient=HORIZONTAL)

    treeview = ttk.Treeview(tree_frame,
                            columns=('invoice', 'name', 'contact', 'description'),
                            show='headings',
                            yscrollcommand=scroll_y.set,
                            xscrollcommand=scroll_x.set)

    scroll_y.pack(side=RIGHT, fill=Y)
    scroll_x.pack(side=BOTTOM, fill=X)
    scroll_y.config(command=treeview.yview)
    scroll_x.config(command=treeview.xview)

    treeview.heading('invoice', text='Invoice Id',anchor='center')
    treeview.heading('name', text='Supplier Name',anchor='center')
    treeview.heading('contact', text='Supplier Contact',anchor='center')
    treeview.heading('description', text='Description',anchor='center')

    treeview.column('invoice', width=100,anchor='center')
    treeview.column('name', width=150,anchor='center')
    treeview.column('contact', width=140,anchor='center')
    treeview.column('description', width=200,anchor='center')

    treeview.pack(fill=BOTH, expand=1)

    treeview_data(treeview)
    treeview.bind('<ButtonRelease-1>',lambda event :select_data(event,invoice_entry,name_entry,contact_entry,description_text,treeview))