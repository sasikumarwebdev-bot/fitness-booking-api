# 🏋️ Fitness Booking API

A robust REST API built with **FastAPI** and **PostgreSQL** for managing a fitness studio. This system allows users to sign up, view class schedules, and book slots in real-time, while administrators can manage class creation.

## 🚀 Features

* **User Authentication:** Secure Signup/Login using JWT (JSON Web Tokens).
* **Class Management:** Create and view upcoming fitness classes (Yoga, HIIT, Zumba).
* **Booking System:** Users can book classes with automated slot availability checks.
* **Database:** Persistent storage using PostgreSQL with SQLAlchemy ORM.
* **Validation:** Robust data validation using Pydantic schemas.
* **Timezone Handling:** All class times are managed in **IST (Indian Standard Time)**.

---

## 🛠️ Tech Stack

* **Framework:** Python 3.10+ | FastAPI
* **Database:** PostgreSQL
* **ORM:** SQLAlchemy
* **Authentication:** JWT (PyJWT/Passlib)
* **Server:** Uvicorn

---

## ⚙️ Setup & Installation

Follow these steps to run the project locally.

### 1. Clone the Repository
```bash
git clone [https://github.com/sasikumarwebdev-bot/fitness-booking-api.git](https://github.com/sasikumarwebdev-bot/fitness-booking-api.git)
cd fitness-booking-api