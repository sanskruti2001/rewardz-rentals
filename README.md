# 📚 Rewardz Student Book Rental App

A Django-based web application where students can rent books for **free for the first month**.  
After one month, a rental fee is calculated automatically based on the **book's page count / 100**.  

---

## 🚀 Features

- Student registration and book rental system  
- Auto-calculation of rental fee after one month  
- Admin panel to manage students, books, and rentals  
- Aadhaar verification using UIDAI sandbox API  
- Simple and user-friendly UI  

---

## 🛠️ Tech Stack

- **Backend:** Python, Django  
- **Frontend:** HTML, CSS, Bootstrap  
- **Database:** SQLite (can be switched to MySQL/PostgreSQL)  
- **Version Control:** Git, GitHub  

---

## ⚙️ Setup Instructions

Follow these steps to set up the project locally:

### 1️⃣ Clone the repository
```bash
git clone https://github.com/sanskruti2001/rewardz-rentals.git
cd rewardz-rentals


### 2️⃣ Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate # On Windows


# 3️⃣ Install dependencies
pip install -r requirements.txt


# 4️⃣ Apply migrations
python manage.py makemigrations
python manage.py migrate


# 5️⃣ Create a superuser (for admin access)
python manage.py createsuperuser


# 6️⃣ Run the development server
python manage.py runserver


Now visit 👉 http://127.0.0.1:8000 to access the app.
Admin panel is available at http://127.0.0.1:8000/admin/