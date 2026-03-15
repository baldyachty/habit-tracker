<h1 align="center">Habit Tracker (Pixe.la API) 🚲📊</h1>

<div align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Pixe.la_API-Green?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/HTTP_Methods-POST_PUT_DELETE-blue?style=for-the-badge"/>
</div>

---

## 📌 Overview
The Habit Tracker is a Python-based automation tool that tracks personal goals such as cycling distance or coding hours and visualizes them on a GitHub-style contribution graph. This project demonstrates proficiency in interacting with RESTful APIs using the requests library, specifically focusing on secure authentication and various HTTP request types (POST, PUT, DELETE).

---

## ⚙️ Core Features
* **Full CRUD Functionality:** Implements Create, Read, Update, and Delete operations for "pixels" (daily logs) on the graph.
* **Secure Authentication:** Utilizes custom HTTP headers (X-USER-TOKEN) to ensure sensitive API tokens are never exposed in the URL.
* **Automated Date Tracking:** Uses Python's datetime module to automatically format and log progress for the current day.
* **Data Persistence:** Updates and modifies existing data points remotely to maintain accurate historical records.

---

## 🚀 Setup & Usage

### 1. Environment Variables
Create a .env file in the root directory to store your credentials securely:
PIXELA_USERNAME=your_username
PIXELA_TOKEN=your_secret_token

### 2. Installation
pip install -r requirements.txt

### 3. Running the Tracker
The script is configured to log daily progress. Simply call the functions in main.py to post your activity. For example, to add 10km to your cycling graph:
create_pixel(quantity=10)

---

**Maintained by [baldyachty](https://github.com/baldyachty)**
