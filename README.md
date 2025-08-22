# System Monitoring Dashboard

A web-based dashboard to monitor system and process information from multiple Windows hosts. The dashboard is built with **Django** and **Django REST Framework**, and includes a Python agent script that collects system and process data and sends it to the server.

---

## Features

- Monitor multiple systems/hosts
- View CPU and memory usage per system
- View running processes with collapsible sub-process hierarchy
- Refreshing any page redirects back to the home page `/`
- Easy setup and run

---

## Requirements

- Python 3.10+
- pip
- Windows OS (for agent script)
- Optional: PyInstaller (if you want a standalone EXE for the agent)

---

## Project Structure

SystemMonitoring/
│
├── README.md # Project documentation
├── requirements.txt # Python packages
├── manage.py # Django manage file
├── db.sqlite3 # Optional (or use migrations)
├── agent/ # Agent script folder
│ └── automate.py # Python agent to collect and send data
├── system_monitoring/ # Django app folder
│ ├── models.py
│ ├── views.py
│ ├── urls.py
│ ├── templates/
│ │ └── dashboard.html
└── SystemMonitoring/ # Django project folder
├── settings.py
├── urls.py
└── wsgi.py


---

## Setup Instructions

1. **Clone the project**
  ```bash
  git clone https://github.com/<your-username>/SystemMonitoring.git
  cd SystemMonitoring

2. **Install dependencies**
    pip install -r requirements.txt

3. **Apply database migrations**
  python manage.py makemigrations
  python manage.py migrate

4.**Run the Django server**
  python manage.py runserver 1001
Open the dashboard in your browser: http://127.0.0.1:1001/


## Agent (System Monitoring Script)
The agent collects system and process info and sends it to the Django server.

1.**Navigate to the agent/ folder:**
   cd agent
2.**Run the agent:**
  python automate.py

Optional: Create a Standalone EXE

Convert the Python agent to a standalone EXE using PyInstaller:
  cd agent
  pyinstaller --onefile automate.py




