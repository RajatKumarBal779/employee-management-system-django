# 👨‍💼 Django Employee Management System

A simple Employee Management System built using **Django (Function Based Views)**.  
This application allows users to perform full CRUD operations (Create, Read, Update, Delete) on employee records.

---

## 📌 Overview

The Django Employee Management System is a web-based CRUD application that enables users to:

- View all employees
- Add new employees
- Update employee details
- Delete employee records

The project uses Django ModelForm for handling forms and Bootstrap for UI styling.

It also includes a Faker script to generate dummy employee records.

---

## 🚀 Features

- ✅ Add New Employee
- ✅ View Employee List
- ✅ Update Employee Details
- ✅ Delete Employee Record
- ✅ Admin Panel Integration
- ✅ Bootstrap Styled UI
- ✅ Faker Script for Dummy Data

---

## 🛠 Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML5, Bootstrap 5
- **Database:** SQLite
- **Libraries:** Faker (for test data)

---

## 🧩 Concepts Used

### 🔹 Django Concepts
- Function Based Views (FBV)
- Django Models
- ModelForm
- CRUD Operations
- Template Inheritance
- URL Routing
- Django Admin Customization
- ORM (Object Relational Mapping)
- Redirect Function

### 🔹 Frontend Concepts
- HTML Forms
- Bootstrap Table Styling
- Template Blocks
- Responsive Layout

---

## 📂 Project Structure
```
FBVPROJECT/
│
├── fbvproject/              # Main project folder
│   ├── __pycache__/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── templates/
│   └── testapp/
│       ├── addemp.html
│       ├── base.html
│       ├── index.html
│       └── update.html
│
├── testapp/                 # Application folder
│   ├── __pycache__/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
│
├── .gitignore
├── db.sqlite3
├── manage.py
├── populate.py
└── requirements.txt
```
--- 

## ⚙️ How To Run

- Clone the Repository `git clone https://github.com/rajatkumarbal779/django-employee-management-system.git`
- Navigate to Project Directory`cd django-employee-management-system`
- Install Dependencies `pip install django faker`
- Apply Migrations `python manage.py migrate`
- (Optional) Populate Dummy Data `python populate.py`
- Run Development Server `python manage.py runserver`
- Open in Browser `http://127.0.0.1:8000/`

 ---

## Author & Contact
<strong>Rajat Kumar Bal</strong><br>
📧 Email: rajatkumarbal961@gmail.com<br>
🔗 <a href="https://www.linkedin.com/in/rajat-kumar-bal">LinkedIn</a>
<div align = 'center'>
   Made With 💖  by <strong>Rajat</strong>
</div>
