# 🏨 Luxuria Hotel Management System

<p align="center">
  <b>A Complete CLI-Based Hotel Booking & Management System</b><br>
  Built with Python + MySQL
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/MySQL-Database-orange?style=for-the-badge&logo=mysql">
  <img src="https://img.shields.io/badge/Status-Working-success?style=for-the-badge">
  <img src="https://img.shields.io/badge/Made%20By-Jithin%20Mathew-purple?style=for-the-badge">
</p>

---

## ✨ Overview

**Luxuria Hotel Management System** is a feature-rich Python project that simulates a real-world hotel booking experience.
It allows users to register, book rooms, manage reservations, and access premium services like meals, taxis, and experiences — all powered by a MySQL database.

---

## 🚀 Features

### 👤 User Management

* Secure guest registration & login
* Password input using hidden dialog (Tkinter)
* Guest archiving & reactivation system

### 🛏️ Room Booking System

* Search rooms by:

  * Type
  * Price range
  * Availability
* Real-time room availability tracking
* Automatic booking ID generation

### 💰 Smart Pricing

* Calculates total cost based on stay duration
* 🎉 **10% discount** for stays longer than 3 nights

### 📋 Booking Management

* View all bookings
* Cancel bookings
* Auto-update room availability

### 🌟 Additional Services

* 🍽️ Meal booking (Veg / Non-Veg)
* 🚖 Taxi booking (with time selection)
* 🎡 Experience booking (movies, parks, etc.)

### 🏨 Hotel Extras

* Amenities display (Wi-Fi, Gym, Pool)
* Special offers system

---

## 🛠️ Tech Stack

| Technology | Purpose       |
| ---------- | ------------- |
| Python     | Core logic    |
| MySQL      | Database      |
| Tkinter    | Password UI   |
| datetime   | Date handling |

---

## 📂 Project Structure

```bash
Hotel Management System.py   # Main application file
README.md                   # Project documentation
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/jithin2007/Luxuria-Hotel-Management-System-Python.git
cd Luxuria-Hotel-Management-System-Python
```

---

### 2️⃣ Install Dependencies

```bash
pip install mysql-connector-python
```

---

### 3️⃣ Setup MySQL Database

```sql
CREATE DATABASE hotel;
```

Update credentials inside the code:

```python
host='localhost'
user='root'
passwd='your_password'
database='hotel'
```

---

### 4️⃣ Run the Application

```bash
python "Hotel Management System.py"
```

---

## 🧠 How It Works

```text
Register/Login → Search Room → Book Room → Add Services → Manage Bookings
```

* Rooms are stored in the database
* Availability updates automatically
* Guests are archived when inactive
* Services are linked to active bookings

---

## 🗄️ Database Schema

* **guests** → User details & services
* **rooms** → Room types & pricing
* **bookings** → Reservation records
* **archives** → Old/inactive users

---

## 📸 Demo (Example Flow)

```text
****Welcome to the Luxuria Hotel****
1. Register Guest
2. Login
3. Exit
```

```text
Available rooms:
Room ID: 1, Type: Single, Price: 1000, Available: 10
```

```text
Room booked successfully!
Booking ID: 12
Total bill: 2700 (discount applied)
```

---

## ⚠️ Limitations

* CLI-based (no full GUI yet)
* Passwords are not encrypted
* Requires local MySQL setup

---

## 🔮 Future Improvements

* 🌐 Convert to Flask/Django web app
* 🔐 Add password hashing (security)
* 📊 Admin dashboard
* 💳 Payment integration
* 📱 Full GUI / mobile app

---

## 👨‍💻 Author

**Jithin Mathew**

---

## 🌟 Show Your Support

If you like this project:

* ⭐ Star the repo
* 🍴 Fork it
* 🛠️ Improve it

---

<p align="center">
  Built with 💻 + ☕ + late nights
</p>
