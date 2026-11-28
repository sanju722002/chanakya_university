# Chanakya University Management System

## Project Overview

The **Chanakya University Management System** is a web-based application developed using Python, Django and Django REST Framework. The project provides a backend structure for managing important university-related information through three main modules: Courses Management, Hostel Management and Transport Management.

The application uses PostgreSQL for database management and REST APIs to retrieve and manage information.

## Features

### 1. Courses Management
- Manage departments and courses.
- Maintain faculty information associated with courses.
- Store student registration inquiries.
- Retrieve course information through REST APIs.
- Retrieve faculty information based on course ID.

### 2. Hostel Management
- Maintain hostel room types.
- Store total room information.
- Associate hostel records with courses.
- Retrieve hostel information through REST APIs.

### 3. Transport Management
- Maintain transport routes.
- Store bus numbers and seat details.
- Associate buses with their respective routes.
- Retrieve transport information through REST APIs.

### 4. Student Registration
- Student inquiry registration endpoint.
- Collect student name, course, email and phone number.
- Store consent information.

## Technologies Used

- **Programming Language:** Python
- **Backend Framework:** Django 6.0
- **API Framework:** Django REST Framework
- **Database:** PostgreSQL
- **Frontend:** HTML, CSS and JavaScript
- **Version Control:** Git and GitHub

## Project Structure

```text
chanakya_university/
│
├── chanakya_university/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── courses/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
│
├── hostel/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
│
├── transport/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
│
├── templates/
│   └── home.html
│
├── manage.py
├── requirements.txt
└── .gitignore
```

## API Endpoints

| Module | Endpoint | Method |
|---|---|---|
| Student Registration | `/api/register/` | POST |
| Course Registration | `/api/courses/register/` | POST |
| Course List | `/api/courses/courses/` | GET |
| Faculty Details | `/api/courses/faculty/<id>/` | GET |
| Hostel Information | `/api/hostel/hostel/` | GET |
| Transport Information | `/api/transport/transport/` | GET |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sanju722002/chanakya_university.git
```

### 2. Navigate to the project directory

```bash
cd chanakya_university
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows:

```powershell
.\venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure PostgreSQL

Create the PostgreSQL database and configure the required database environment variables according to the Django settings.

### 7. Apply database migrations

```bash
python manage.py migrate
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open the application at:

`http://127.0.0.1:8000/`

## Database Models

The project contains the following main models:

- **Department:** Stores department names.
- **Course:** Stores course names and associated departments.
- **Faculty:** Stores faculty names and associated courses.
- **StudentInquiry:** Stores student registration inquiry details.
- **Hostel:** Stores hostel room types and room counts.
- **Route:** Stores transport route names.
- **Bus:** Stores bus numbers, seat counts and associated routes.

## Author

**Sanjay M**

GitHub: https://github.com/sanju722002

## Repository

https://github.com/sanju722002/chanakya_university
