# Student Management System

A modern desktop application for managing student records, built with Python, PyQt5 and SQLite. It lets you add, edit, delete and search students through a clean sidebar interface, and shows live statistics on a dashboard. All data is stored locally in a SQLite database, so there is nothing to configure.

Made as a learning project to practice GUI development and database handling in Python.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![PyQt5](https://img.shields.io/badge/PyQt5-5.15-green)
![SQLite](https://img.shields.io/badge/SQLite-3-lightgrey)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## Features

- **Dashboard** – Live statistics (total, active, inactive, graduated students) + program overview
- **Add Student** – Modal form with validation
- **View All Students** – Clean searchable table
- **Edit / Delete** – Full CRUD with confirmation dialogs
- **Search** – Instant search by Student ID, name, email or program
- **Input Validation** – Required fields, unique Student ID
- **Modern UI** – Sidebar navigation, card-based dashboard, professional styling
- **SQLite Database** – Lightweight, zero-configuration local storage

---

## Screenshots

| Dashboard | Students List | Add / Edit Form |
|---|---|---|
| <img width="663" height="436" alt="dashboard" src="https://github.com/user-attachments/assets/6f97fd16-55af-45f8-81de-00b2264482df" /> | <img width="658" height="440" alt="all student" src="https://github.com/user-attachments/assets/5c34db20-e33b-4f4d-be77-a048e54b9330" /> | <img width="659" height="439" alt="add students" src="https://github.com/user-attachments/assets/c31c2f8f-437f-4b9c-b26a-aaf98094fc7e" /> |
| Statistics cards & overview | Searchable table with status colors | Clean modal form |

---

## Project Structure

```
student_management_system/
├── main.py                 # Application entry point
├── main_window.py          # Main window + forms + logic
├── database.py             # SQLite database layer
├── styles/
│   └── style.qss           # Modern QSS stylesheet
├── requirements.txt
├── README.md
└── students.db             # Created automatically on first run
```

---

## Requirements

- Python 3.8 or higher
- PyQt5

```bash
pip install -r requirements.txt
```

---

## How to Run

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/student-management-system.git
cd student-management-system

# Install dependencies
pip install -r requirements.txt

# Launch the application
python main.py
```

The SQLite database (`students.db`) is created automatically in the project folder on first launch.

---

## Usage Guide

1. **Dashboard**  
   View total students and status breakdown at a glance.

2. **All Students**  
   - Browse the full list  
   - Use the search box (top-right) to filter by name or ID  
   - Select a row → **Edit** or **Delete**  
   - Double-click a row to edit quickly

3. **Add Student**  
   Click the sidebar button or the “＋ Add Student” toolbar button.  
   Fill the form (fields marked * are required) and save.

---

## Database Schema

| Column           | Type      | Notes                          |
|------------------|-----------|--------------------------------|
| id               | INTEGER   | Primary key (auto)             |
| student_id       | TEXT      | Unique business ID             |
| first_name       | TEXT      | Required                       |
| last_name        | TEXT      | Required                       |
| email            | TEXT      | Optional                       |
| phone            | TEXT      | Optional                       |
| date_of_birth    | TEXT      | YYYY-MM-DD                     |
| gender           | TEXT      | Male / Female / Other          |
| address          | TEXT      | Optional                       |
| enrollment_date  | TEXT      | YYYY-MM-DD                     |
| program          | TEXT      | e.g. Computer Science          |
| year_level       | INTEGER   | 1–6                            |
| status           | TEXT      | Active / Inactive / Graduated / Suspended |
| created_at       | TIMESTAMP | Auto                           |
| updated_at       | TIMESTAMP | Auto on update                 |

---

## Customization

- **Colors & fonts** → edit `styles/style.qss`
- **New fields** → update `database.py` + the form in `main_window.py`
- **Qt Designer** → You can redesign the UI in Qt Designer and load `.ui` files with `uic.loadUi()` if preferred.

---

## License

MIT License – feel free to use, modify and distribute.

---

## Author

Created as a professional desktop application example using Python + PyQt5.

Made by Isra Jrad
```
