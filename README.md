# 🐞 Bug Tracking System (Django)

## 📌 Project Overview

This is a **Bug Tracking System** built using Django that helps teams manage, assign, and track bugs efficiently. It supports role-based access for Admin, Manager, and Developer.

---

## 🚀 Features

* 🔐 User Authentication (Login / Logout)
* 👥 Role-Based Access (Admin, Manager, Developer)
* 🐛 Bug/Task Creation
* 📋 Task Assignment to Developers
* 🔄 Status Tracking (Open / In Progress / Closed)
* 🧾 User Profile Management

---

## 🛠️ Tech Stack

* **Backend:** Python, Django
* **Database:** SQLite
* **Frontend:** HTML, CSS
* **Version Control:** Git

---

## 📂 Project Structure

```
BugTracking/
│── _auth/        # Authentication module
│── _profile/     # User profile & roles
│── core/         # Main app (tasks, views)
│── manage.py
│── db.sqlite3
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```
git clone - https://github.com/Tharini-P659/BugTrackingSystem
cd BugTrackingSystem
```

### 2. Create virtual environment

```
python -m venv venv
```

### 3. Activate virtual environment

* Windows:

```
venv\Scripts\activate
```

### 4. Install dependencies

```
pip install django
```

### 5. Run migrations

```
python manage.py migrate
```

### 6. Create superuser (Admin)

```
python manage.py createsuperuser
```

### 7. Run server

```
python manage.py runserver
```

---

## 🔑 Access URLs

* Admin Panel → http://127.0.0.1:8000/admin
* Application → http://127.0.0.1:8000/

---

## 👤 Roles Explained

* **Admin:** Full access, manage users and data
* **Manager:** Assign tasks and monitor progress
* **Developer:** Work on assigned bugs

---

## 🧠 How It Works

1. User logs into the system
2. Manager creates and assigns bugs
3. Developer updates task status
4. Admin monitors the entire workflow

---

## 🎯 Future Improvements

* Email notifications
* Priority levels for bugs
* File attachments
* Dashboard analytics

---

## 📌 Author

**Tharini P**

---

## ⭐ Note

This project is built for learning and interview purposes to demonstrate Django skills and real-world application development.
