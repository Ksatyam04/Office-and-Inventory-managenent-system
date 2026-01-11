from tkinter import *
from tkinter import ttk
from tkcalendar import DateEntry
import os
import pymysql
from tkinter import messagebox
import re
import time


    

def connect_database():
    try:
        # Establish connection to MySQL server
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='LALITanu@2025'
        )
        cursor = connection.cursor()
        
        # Create and use the database
        cursor.execute('CREATE DATABASE IF NOT EXISTS inventory_system')
        cursor.execute('USE inventory_system')
        
        # Create the employee_data table if it doesn't exist
        cursor.execute(
            '''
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
            '''
        )
        return cursor, connection

    except Exception as e:
        messagebox.showerror(
            'Error', 
            'Database connectivity issue. Please try again.\n\nMake sure MySQL is running.'
        )
        print("Error:", e)
        return None, None
    

def treeview_data():
    cursor, connection = connect_database()
    if not cursor or not connection:
        return

    # Clear existing data in the Treeview
    employee_treeview.delete(*employee_treeview.get_children())

    try:
        # Fetch all data, ensure it is sorted by empid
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
    """Validate all employee data fields."""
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
            # Validate employee data
            validation_error = validate_employee_data(empid, name, email, gender, dob, Contact, employment_type, education, work_shift, address, doj, salary, user_type, password)
            if validation_error:
                messagebox.showerror("Validation Error", validation_error)
                return

            # Check for duplicate empid
            cursor.execute('SELECT * FROM employee_data WHERE empid = %s', (int(empid),))
            existing_employee = cursor.fetchone()
            
            if existing_employee:
                messagebox.showerror('Error', f'Employee with ID {empid} already exists!')
                return

            # Insert new employee if not duplicate
            cursor.execute(
                '''
                INSERT INTO employee_data (
                    empid, name, email, gender, dob, Contact, employment_type,
                    education, work_shift, address, doj, salary, user_type, password
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ''',
                (
                    int(empid), name, email, gender, dob, Contact, employment_type,
                    education, work_shift, address, doj, salary, user_type, password
                )
            )

            connection.commit()
            treeview_data()  # Refresh the data in the Treeview
            messagebox.showinfo('Success', 'Data inserted successfully!')

        except Exception as e:
            messagebox.showerror('Database Error', f'Error inserting data:\n{e}')
        finally:
            connection.close()






      














def  employee_form(window):
    global back_image,employee_treeview
    employee_frame=Frame(window,bg='white')
    employee_frame.place(x=0,y=0,relwidth=1,relheight=1)
    heading_Label=Label(employee_frame,text='Manage Employee Details', font=('times new roman',16,'bold'),
                        bg='#0f4d7d',fg='white')
    heading_Label.place(x=0,y=0,relwidth=1)
    back_image=PhotoImage(file='arrow.png')
    
#top searching button
    top_frame=Frame(employee_frame,bg='white')
    top_frame.place(x=0,y=40,relwidth=1,height=235)
    back_button=Button(top_frame , image=back_image ,bd=0,cursor='hand2', bg='white',command=lambda: employee_frame.place_forget())
    back_button.place(x=10,y=0)

    search_frame=Frame(top_frame,bg='white')
    search_frame.pack()
    search_combobox=ttk.Combobox(search_frame,values=('Id','Name','Email'),font=('times new roman',12),state='readonly')
    search_combobox.set('Search By')
    search_combobox.grid(row=0,column=0,padx=20)
    search_entry=Entry(search_frame,font=('times new roman',12),bg='yellow')
    search_entry.grid(row=0,column=1)
    
    search_button=Button(search_frame,text='SEARCH',font=('times new roman',12),fg='white', bg='#0f4d7d',width=10,cursor='hand2')
    search_button.grid(row=0,column=2,padx=20)

    search_button=Button(search_frame,text='Show All',font=('times new roman',12),fg='white',bg='#0f4d7d',width=10,cursor='hand2')
    search_button.grid(row=0,column=3,padx=10)
    
    horizontal_scrollbar=Scrollbar(top_frame,orient=HORIZONTAL)
    vertical_scrollbar=Scrollbar(top_frame,orient=VERTICAL)
    
    
    employee_treeview=ttk.Treeview(top_frame,columns=('empid','name','email','gender','dob','Contact','employment_type',
                                                      'education','work_shift','address','doj','salary','usertype'),show='headings',
                                   yscrollcommand=vertical_scrollbar.set,xscrollcommand=horizontal_scrollbar.set)
    
    
    horizontal_scrollbar.pack(side=BOTTOM,fill=X)
    vertical_scrollbar.pack(side=RIGHT,fill=Y,pady=(10,0))
    horizontal_scrollbar.config(command=employee_treeview.xview)   
    vertical_scrollbar.config(command=employee_treeview.yview)  
    employee_treeview.pack(pady=(10,0))


    

    
    employee_treeview.heading('empid',text='EmpId')
    employee_treeview.heading('name',text='Name')
    employee_treeview.heading('email',text='Email')
    employee_treeview.heading('gender',text='Gender')
    employee_treeview.heading('dob',text='Date of Birth')
    employee_treeview.heading('Contact',text='Contact')
    employee_treeview.heading('employment_type',text='Employment Type')
    employee_treeview.heading('education',text='Education')
    employee_treeview.heading('work_shift',text='Work Shift')
    employee_treeview.heading('address',text='Address')
    employee_treeview.heading('doj',text='Date of joining')
    employee_treeview.heading('salary',text='Salary')
    employee_treeview.heading('usertype',text='User Type')
    
    employee_treeview.column('empid',width=60)
    employee_treeview.column('name',width=140)
    employee_treeview.column('email',width=180)
    employee_treeview.column('gender',width=80)
    employee_treeview.column('dob',width=100)
    employee_treeview.column('Contact',width=100)
    employee_treeview.column('employment_type',width=120)
    employee_treeview.column('education',width=120)
    employee_treeview.column('work_shift',width=100)
    employee_treeview.column('address',width=200)
    employee_treeview.column('doj',width=100)
    employee_treeview.column('salary',width=140)
    employee_treeview.column('usertype',width=120)


   # treeview_data() #----------------------------------------->
    
    #DETAIL FRAME
    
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
    
    dob_date_entry=DateEntry(detail_frame,width=18,font=('times new roman',12),state='readonly',date_pattern='dd/mm/yy')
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
    
    doj_date_entry=DateEntry(detail_frame,width=18,font=('times new roman',12),state='readonly',date_pattern='dd/mm/yy')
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

    update_button=Button(button_frame,text='Update',font=('times new roman',12),fg='white',bg='#0f4d7d',width=10,cursor='hand2')
    update_button.grid(row=0,column=1,padx=20)
    
    delete_button=Button(button_frame,text='Delete',font=('times new roman',12),fg='white', bg='#0f4d7d',width=10,cursor='hand2')
    delete_button.grid(row=0,column=2, padx=20)
    
    clear_button=Button(button_frame,text='Clear',font=('times new roman',12),fg='white', bg='#0f4d7d',width=10,cursor='hand2')
    clear_button.grid(row=0,column=3, padx=20)
    