from tkinter import *
from tkinter import ttk
from tkcalendar import DateEntry
import os
import pymysql
from tkinter import messagebox
import re
import time


    

def create_database_table():
        cursor,connection=connect_database()
        cursor.execute('CREATE DATABASE IF NOT EXISTS inventory_system')
        cursor.execute('USE inventory_system')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS employee_data (
                empid INT PRIMARY KEY,
                name VARCHAR(100),
                email VARCHAR(100),
                gender VARCHAR(50),
                dob VARCHAR(30),
                Contact VARCHAR(30),
                employment_type VARCHAR(50),
                education VARCHAR(50),
                work_shift VARCHAR(50),
                address VARCHAR(100),
                doj VARCHAR(30),
                salary VARCHAR(50),
                user_type VARCHAR(50),
                password VARCHAR(50)
            )
        ''')



def connect_database():
    try:
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='@123456789',
            database='inventory_system'  # Database selected!
        )
        cursor = connection.cursor()
        return cursor, connection
    except Exception as e:
        messagebox.showerror('Error', 'Database connectivity issue. Please try again.\n\nMake sure MySQL is running.')
        print("Error:", e)
        return None, None


















def treeview_data():
    cursor, connection = connect_database()
    if not cursor or not connection:
        return
    employee_treeview.delete(*employee_treeview.get_children())
    try:
        cursor.execute('SELECT * FROM employee_data ORDER BY empid ASC')
        employee_records = cursor.fetchall()
        for record in employee_records:
            employee_treeview.insert('', 'end', values=record)
    except Exception as e:
        print(f"Error fetching data: {e}")
    finally:
        cursor.close()
        connection.close()

def validate_employee_data(empid, name, email, gender, dob, Contact, employment_type, education, work_shift, address, doj, salary, user_type, password):
    if empid == '' or not empid.isdigit():
        return "Employee ID is required and must be numeric."
    if name == '':
        return "Employee name is required."
    if email == '' or "@" not in email:
        return "Valid email is required."
    if gender == 'Select Gender':
        return "Please select a valid gender."
    if len(Contact) != 10 or not Contact.isdigit():
        return "Contact number must be a 10-digit numeric value."
    if employment_type == 'Select type':
        return "Please select a valid employment type."
    if education == 'select education':
        return "Please select a valid education."
    if work_shift == 'Select shift':
        return "Please select a valid work shift."
    if address.strip() == '':
        return "Address is required."
    if doj == '':
        return "Date of joining is required."
    if salary == '' or not salary.isdigit():
        return "Salary must be a numeric value."
    if user_type == 'Select user type':
        return "Please select a valid user type."
    if password == '':
        return "Password is required."
    return None


def select_data(event ,empid_entry, name_entry, email_entry,dob_date_entry, gender_combobox,Contact_entry,
        employment_type_combobox,education_combobox,work_shift_combobox,address_text,doj_date_entry,
        salary_entry,usertype_combobox, password_entry):
    index=employee_treeview.selection()
    content=employee_treeview.item(index)
    row=content['values']
    clear_fields(empid_entry, name_entry, email_entry,dob_date_entry, gender_combobox,Contact_entry,
        employment_type_combobox,education_combobox,work_shift_combobox,address_text,doj_date_entry,
        salary_entry,usertype_combobox, password_entry,False)


    empid_entry.insert(0,row[0])
    name_entry.insert(0,row[1])
    email_entry.insert(0,row[2])
    dob_date_entry.set_date(row[4])
    gender_combobox.set(row[3])
    Contact_entry.insert(0,row[5])
    employment_type_combobox.set(row[6])
    education_combobox.set(row[7])
    work_shift_combobox.set(row[8])
    address_text.insert(1.0,row[9])
    doj_date_entry.set_date(row[10])
    salary_entry.insert(0,row[11])
    usertype_combobox.set(row[12])
    password_entry.insert(0,row[13])
    
    













def add_employee(empid, name, email, gender, dob, Contact, employment_type, education, work_shift, address, doj, salary, user_type, password):
    if (
        empid == '' or name == '' or email == '' or gender == 'Select Gender' or
        Contact == '' or employment_type == 'Select type' or education == 'select education' or
        work_shift == 'Select shift' or address.strip() == '' or salary == '' or
        user_type == 'Select user type' or password == ''
    ):
        messagebox.showerror('Error', 'All fields are required')
    else:
        cursor, connection = connect_database()
        if not cursor or not connection:
            return
        try:
            validation_error = validate_employee_data(empid, name, email, gender, dob, Contact, employment_type, education, work_shift, address, doj, salary, user_type, password)
            if validation_error:
                messagebox.showerror("Validation Error", validation_error)
                return
            cursor.execute('SELECT * FROM employee_data WHERE empid = %s', (int(empid),))
            existing_employee = cursor.fetchone()
            if existing_employee:
                messagebox.showerror('Error', f'Employee with ID {empid} already exists!')
                return
            address=address.strip()
            cursor.execute('''
                INSERT INTO employee_data (
                    empid, name, email, gender, dob, Contact, employment_type,
                    education, work_shift, address, doj, salary, user_type, password
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ''', (
                int(empid), name, email, gender, dob, Contact, employment_type,
                education, work_shift, address, doj, salary, user_type, password
            ))
            connection.commit()
            treeview_data()
            messagebox.showinfo('Success', 'Data inserted successfully!')
        except Exception as e:
            messagebox.showerror('Database Error', f'Error inserting data:\n{e}')
        finally:
            connection.close()







#for clear button
def clear_fields(empid_entry, name_entry, email_entry,dob_date_entry, gender_combobox,Contact_entry,
        employment_type_combobox,education_combobox,work_shift_combobox,address_text,doj_date_entry,
        salary_entry,usertype_combobox, password_entry,check):
    
 
   empid_entry.delete(0,END)
   name_entry.delete(0,END)
   email_entry.delete(0,END)
   from datetime import date
   dob_date_entry.set_date(date.today())
   gender_combobox.set('Select Gender')
   Contact_entry.delete(0,END)
   employment_type_combobox.set('Select Type')
   education_combobox.set('Select Education')
   work_shift_combobox.set('Select work Shift')
   address_text.delete(1.0,END)
   doj_date_entry.set_date(date.today())
   salary_entry.delete(0,END)
   usertype_combobox.set('Select user type')
   password_entry.delete(0,END)
   if check:
      employee_treeview.selection_remove(employee_treeview.selection())

def update_employee(empid, name, email, gender, dob, Contact, employment_type, education, work_shift, 
                    address, doj, salary, user_type, password):
    selected = employee_treeview.selection()
    if not selected:
        messagebox.showerror('Error', 'no row is selected')
    else:
        cursor, connection = connect_database()
        if not cursor or not connection:
            return

        try:
            cursor.execute('use inventory_system')
            cursor.execute('SELECT * from employee_data WHERE empid=%s', (empid,))
            current_data = cursor.fetchone()
            current_data = current_data[1:]

            new_data = (name, email, gender, dob, Contact, employment_type, education, work_shift, 
                        address, doj, salary, user_type, password)

            if current_data == new_data:
                messagebox.showinfo('Information', 'No changes detected')
                return

            cursor.execute('UPDATE employee_data SET name=%s,email=%s,gender=%s, dob=%s,Contact=%s,employment_type=%s,' 
                           'education=%s,work_shift=%s,address=%s,doj=%s,salary=%s,user_type=%s,password=%s WHERE empid=%s',
                           (name, email, gender, dob, Contact, employment_type, education, work_shift, 
                            address, doj, salary, user_type, password, empid,))

            connection.commit()
            treeview_data()
            messagebox.showerror('Success', 'Data is updated successfully')
            return

        except Exception as e:
            messagebox.showerror('Eroor', f'error due to {e}')

        finally:
            cursor.close()
            connection.close()




#code for delete 


def delete_employee(empid):


     selected=employee_treeview.selection()
     if not selected:
        messagebox.showerror('Error','no row is selected')
     else:
         result=messagebox.askyesno('confirm','Do you really want to delete the record')
         if result:
          cursor,connection=connect_database()
          if not cursor or not connection:
            return
          try:
            cursor.execute('use inventory_system')
            cursor.execute('DELETE FROM employee_data where empid=%s',(empid,))
            connection.commit()
            treeview_data()
            messagebox.showinfo('Success','Record is deleted')
          except Exception as e:
            messagebox.showerror('Eroor', f'error due to {e}')

          finally:
            cursor.close()
            connection.close()
        


def search_employee(search_option,value):
    if search_option=='Search By':
         messagebox.showerror('Error','No option is selected')
    elif value=='':
        messagebox.showerror('Error','Enter the value to Search') 
    else:
         search_option=search_option.replace(' ','_')
         cursor,connection=connect_database()
         if not cursor or  not connection:
             return
         try:
            cursor.execute('use inventory_system')
            cursor.execute(f'SELECT * from employee_data WHERE {search_option} like %s',f'%{value}%')
            records=cursor.fetchall()
            employee_treeview.delete(*employee_treeview.get_children())
            for record in records:
                employee_treeview.insert('',END,value=record)  

         except Exception as e:
            messagebox.showerror('Eroor', f'error due to {e}')

         finally:
            cursor.close()
            connection.close()    
            
def show_all(search_entry,search_combobox):
    treeview_data()
    search_entry.delete(0,END)
    search_combobox.set('Search By')

       

#  for login

def fetch_employee_data(empid, password):
    cursor, connection = connect_database()
    if not cursor or not connection:
        return False

    try:
        cursor.execute('USE inventory_system')  # Switch to your database
        cursor.execute('SELECT empid, password FROM employee_data WHERE empid=%s', (empid,))
        employee_data = cursor.fetchone()

        if employee_data and employee_data[1] == password:  # Check if password matches
            return True  # Employee found and password is correct
        else:
            return False  # Employee not found or password incorrect

    except Exception as e:
        messagebox.showerror('Error', f'Error fetching employee data: {e}')
        return False

    finally:
        cursor.close()
        connection.close()


# for forget password



def fetch_employee_for_password_reset(empid, name):
    cursor, connection = connect_database()
    if not cursor or not connection:
        return None

    try:
        cursor.execute('USE inventory_system')
        cursor.execute('SELECT * FROM employee_data WHERE empid=%s', (str(empid),))
        employee_data = cursor.fetchone()

        

        if employee_data and " ".join(employee_data[1].split()).lower() == " ".join(name.split()).lower():
            return employee_data
        else:
            return None

    except Exception as e:
        messagebox.showerror('Error', f'Error fetching employee data: {e}')
        return None

    finally:
        cursor.close()
        connection.close()


        












def employee_form(window):
    global back_image, employee_treeview
    employee_frame = Frame(window, bg='white')
    employee_frame.place(x=0, y=0, relwidth=1, relheight=1)
    heading_Label = Label(employee_frame, text='Manage Employee Details', font=('times new roman', 16, 'bold'),
                          bg='#0f4d7d', fg='white')
    heading_Label.place(x=0, y=0, relwidth=1)
    back_image = PhotoImage(file='arrow.png')

    top_frame = Frame(employee_frame, bg='white')
    top_frame.place(x=0, y=40, relwidth=1, height=235)
    back_button = Button(top_frame, image=back_image, bd=0, cursor='hand2', bg='white',
                         command=lambda: employee_frame.place_forget())
    back_button.place(x=10, y=0)

    search_frame = Frame(top_frame, bg='white')
    search_frame.pack()
    search_combobox = ttk.Combobox(search_frame, values=('EmpId', 'Name', 'Email','Employment_type'), font=('times new roman', 12), state='readonly')
    search_combobox.set('Search By')
    search_combobox.grid(row=0, column=0, padx=20)
    search_entry = Entry(search_frame, font=('times new roman', 12), bg='yellow')
    search_entry.grid(row=0, column=1)

    search_button = Button(search_frame, text='SEARCH', font=('times new roman', 12), fg='white', bg='#0f4d7d', width=10, cursor='hand2',command= lambda: search_employee(search_combobox.get(),search_entry.get()))
    search_button.grid(row=0, column=2, padx=20)

    search_button = Button(search_frame, text='Show All', font=('times new roman', 12), 
    fg='white', bg='#0f4d7d', width=10, cursor='hand2', command=lambda :show_all(search_entry,search_combobox))
    search_button.grid(row=0, column=3, padx=10)

    horizontal_scrollbar = Scrollbar(top_frame, orient=HORIZONTAL)
    vertical_scrollbar = Scrollbar(top_frame, orient=VERTICAL)

    employee_treeview = ttk.Treeview(top_frame, columns=('empid', 'name', 'email', 'gender', 'dob', 'Contact', 'employment_type',
                                                        'education', 'work_shift', 'address', 'doj', 'salary', 'usertype'),
                                     show='headings', yscrollcommand=vertical_scrollbar.set, xscrollcommand=horizontal_scrollbar.set)

    horizontal_scrollbar.pack(side=BOTTOM, fill=X)
    vertical_scrollbar.pack(side=RIGHT, fill=Y, pady=(10, 0))
    horizontal_scrollbar.config(command=employee_treeview.xview)
    vertical_scrollbar.config(command=employee_treeview.yview)
    employee_treeview.pack(pady=(10, 0))

    for col in employee_treeview["columns"]:
        employee_treeview.heading(col, text=col.capitalize(),anchor='center')
        employee_treeview.column(col, width=120,anchor='center')

    treeview_data()

    



    detail_frame=Frame(employee_frame,bg='white')
    detail_frame.place(x=0,y=300,relwidth=1)
    
    empid_label=Label(detail_frame,text='EmpId',font=('times new roman',12),bg='white')
    empid_label.grid(row=0,column=0,padx=30,pady=15,sticky='w')  
    empid_entry=Entry(detail_frame,font=('times new roman',12),bg='yellow')
    empid_entry.grid(row=0,column=1,padx=30,pady=15,sticky='w')
      
    name_label=Label(detail_frame,text='Name',font=('times new roman',12),bg='white')
    name_label.grid(row=0,column=2,padx=50,pady=15,sticky='w')  
    name_entry=Entry(detail_frame,font=('times new roman',12),bg='yellow',width=21)
    name_entry.grid(row=0,column=3,padx=50,pady=15,sticky='w')
    
    
    email_label=Label(detail_frame,text='Email',font=('times new roman',12),bg='white')
    email_label.grid(row=0,column=4,padx=50,pady=15,sticky='w') 
    email_entry=Entry(detail_frame,font=('times new roman',12),bg='yellow',width=18)
    email_entry.grid(row=0,column=5,padx=50,pady=15,sticky='w')

    gender_label=Label(detail_frame,text='Gender',font=('times new roman',12),bg='white')
    gender_label.grid(row=1,column=0,padx=30,pady=15,sticky='w') 

    gender_combobox=ttk.Combobox(detail_frame,values=('Male','transgender', 'Female'),font=('times new roman',12),width=18,state='readonly')
    gender_combobox.set('Select Gender')
    gender_combobox.grid(row=1,column=1)
    
    
    dob_label=Label(detail_frame,text='Date of Birth',font=('times new roman',12),bg='white')
    dob_label.grid(row=1,column=2,padx=50,pady=15,sticky='w') 
    
    dob_date_entry=DateEntry(detail_frame,width=18,font=('times new roman',12),state='readonly',date_pattern='dd/mm/yyyy')
    dob_date_entry.grid(row=1,column=3)
    
    Contact_label=Label(detail_frame,text='Contact',font=('times new roman',12),bg='white')
    Contact_label.grid(row=1,column=4,padx=50,pady=15,sticky='w') 
    
    Contact_entry=Entry(detail_frame,width=18,font=('times new roman',12),bg='yellow')
    Contact_entry.grid(row=1,column=5,padx=50,pady=15,sticky='w')
    
    employment_type_label=Label(detail_frame,text='Employment Type',font=('times new roman',12),bg='white')
    employment_type_label.grid(row=2,column=0,padx=30,pady=15,sticky='w') 

    employment_type_combobox=ttk.Combobox(detail_frame,values=('Full Time','Part Time', 'Casual','Contract','Intern'),font=('times new roman',12),width=18,state='readonly')
    employment_type_combobox.set('Select Type')
    employment_type_combobox.grid(row=2,column=1)
    
    
    education_label=Label(detail_frame,text='Education',font=('times new roman',12),bg='white')
    education_label.grid(row=2,column=2,padx=50,pady=15,sticky='w') 
    
    education_option=["B.Tech","B.Com","M.Com","M.Tech","B.Sc","M.Sc","BBA","MBA","LLB","LLM","B.Arch","M.Arch","Others"]
    education_combobox=ttk.Combobox(detail_frame,values=education_option,font=('times new roman',12), width=18,state='readonly')
    education_combobox.set('Select Education')
    education_combobox.grid(row=2,column=3)
    
    
    work_shift_label=Label(detail_frame,text='Work Shift',font=('times new roman',12),bg='white')
    work_shift_label.grid(row=2,column=4,padx=50,pady=15,sticky='w') 

    work_shift_combobox=ttk.Combobox(detail_frame,values=('Morning','Evening', 'Night'),font=('times new roman',12),width=15,state='readonly')
    work_shift_combobox.set('Select Work Shift')
    work_shift_combobox.grid(row=2,column=5)
    
    address_label=Label(detail_frame,text='Address',font=('times new roman',12),bg='white')
    address_label.grid(row=3,column=0,padx=30,pady=15,sticky='w') 
    address_text=Text(detail_frame, width=21,height=3,font=('times new roman',12),bg='yellow')
    address_text.grid(row=3,column=1,rowspan=2)
    
    doj_label=Label(detail_frame,text='Date of joining',font=('times new roman',12),bg='white')
    doj_label.grid(row=3,column=2,padx=50,pady=15,sticky='w') 
    
    doj_date_entry=DateEntry(detail_frame,width=18,font=('times new roman',12),state='readonly',date_pattern='dd/mm/yyyy')
    doj_date_entry.grid(row=3,column=3)
    
    
    
    usertype_label=Label(detail_frame,text='User Type',font=('times new roman',12),bg='white')
    usertype_label.grid(row=4,column=2,padx=50,pady=15,sticky='w') 


    usertype_combobox=ttk.Combobox(detail_frame,values=('Admin','Employee',),font=('times new roman',12),width=18,state='readonly')
    usertype_combobox.set('Select Work User Type')
    usertype_combobox.grid(row=4,column=3)
    
    
    salary_label=Label(detail_frame,text='Salary',font=('times new roman',12),bg='white')
    salary_label.grid(row=3,column=4,padx=50,pady=15,sticky='w') 
    
    salary_entry=Entry(detail_frame,width=18,font=('times new roman',12),bg='yellow')
    salary_entry.grid(row=3,column=5,padx=50,pady=15,sticky='w')
    
    
    password_label=Label(detail_frame,text='Password',font=('times new roman',12),bg='white')
    password_label.grid(row=4,column=4,padx=50,pady=15,sticky='w') 
    
    password_entry=Entry(detail_frame,width=18,font=('times new roman',12),bg='yellow')
    password_entry.grid(row=4,column=5,padx=50,pady=15,sticky='w')
    
    
    

    button_frame=Frame(employee_frame,bg='white')
    button_frame.place(relx=0.5,y=630,anchor='center')
    
    add_button=Button(button_frame,text='Add',font=('times new roman',12),fg='white', bg='#0f4d7d',width=10,cursor='hand2', command=lambda :add_employee(empid_entry.get(),                                                                                                                                            name_entry.get(),email_entry.get(),gender_combobox.get(),dob_date_entry.get(),
           Contact_entry.get(),employment_type_combobox.get(),
           education_combobox.get(),work_shift_combobox.get(),address_text.get(1.0,END),doj_date_entry.get(),                                                          
           salary_entry.get(),usertype_combobox.get(),password_entry.get()))
    

    add_button.grid(row=0,column=0, padx=20)

    update_button=Button(button_frame,text='Update',font=('times new roman',12),fg='white',bg='#0f4d7d',width=10,cursor='hand2',
     command=lambda:update_employee(empid_entry.get(),                                                                                                                                            name_entry.get(),email_entry.get(),gender_combobox.get(),dob_date_entry.get(),
                Contact_entry.get(),employment_type_combobox.get(),education_combobox.get(),work_shift_combobox.get(),
                address_text.get(1.0,END),doj_date_entry.get(),                                                          
                salary_entry.get(),usertype_combobox.get(),password_entry.get()))
    
    update_button.grid(row=0,column=1,padx=20)
    
    delete_button=Button(button_frame,text='Delete',font=('times new roman',12),fg='white', bg='#0f4d7d',width=10,cursor='hand2',command=lambda :delete_employee(empid_entry.get()))
    delete_button.grid(row=0,column=2, padx=20)
    
    clear_button=Button(button_frame,text='Clear',font=('times new roman',12),fg='white', bg='#0f4d7d',width=10,cursor='hand2',command=lambda:clear_fields(empid_entry, name_entry, email_entry,dob_date_entry, gender_combobox,Contact_entry,
        employment_type_combobox,education_combobox,work_shift_combobox,address_text,doj_date_entry,
        salary_entry,usertype_combobox, password_entry,True))
    clear_button.grid(row=0,column=3, padx=20)



    employee_treeview.bind('<ButtonRelease-1>',lambda event: select_data(event,empid_entry, name_entry, email_entry,dob_date_entry, gender_combobox,Contact_entry,
        employment_type_combobox,education_combobox,work_shift_combobox,address_text,doj_date_entry,
        salary_entry,usertype_combobox, password_entry))
 
    create_database_table()