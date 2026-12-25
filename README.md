# PFS-006 Backend Learning & E-Commerce Project

A hands-on Python backend learning repository containing daily practice exercises, REST API development, MySQL integration, and a React + FastAPI e-commerce application called **ShopEase**.

This repository documents practical learning and implementation of backend development concepts using Python and FastAPI.

## Repository Contents

### 1. Python Backend Learning (Day 1–Day 8)

The `day1` to `day8` folders contain practice code and API exercises.

Topics covered include:

- Synchronous and asynchronous execution
- FastAPI application setup and route creation
- Pydantic models and request data validation
- REST API development
- HTTP methods: GET, POST, PUT, PATCH, DELETE
- Product search and filtering
- Sorting and pagination
- MySQL database connectivity
- Product and category management
- Query validation and API response handling

> Note: The repository currently contains folders for Day 1, Day 2, Day 3, Day 4, Day 5, Day 6, and Day 8.

### 2. E-Commerce React Application – ShopEase

The `E-Commerce-React-App` folder contains a full-stack e-commerce application.

**Frontend**
- React
- Vite
- React Router
- Redux Toolkit
- Axios

**Backend**
- Python
- FastAPI
- MySQL
- Pydantic
- Password hashing
- Email OTP verification

**Application features present in the code**
- User registration and login
- Email verification using OTP
- Product listing and product details
- Product data retrieved from MySQL
- Wishlist functionality
- Add and edit product pages
- Protected routes
- Database health-check endpoints

## Technologies Used

| Area | Technologies |
|---|---|
| Programming Language | Python, JavaScript |
| Backend Framework | FastAPI |
| Data Validation | Pydantic |
| Database | MySQL |
| Frontend | React, HTML, CSS |
| Build Tool | Vite |
| State Management | Redux Toolkit |
| API Requests | Axios |
| Routing | React Router |
| Version Control | Git and GitHub |

## Project Structure

```text
PFS-006-Backend/
│
├── day1/
│   └── day1.py
├── day2/
│   └── day2.py
├── day3/
│   └── day3.py
├── day4/
│   └── day4.py
├── day5/
│   └── day5.py
├── day6/
│   ├── day6.py
│   ├── day6api.py
│   └── requirements.txt
├── day8/
│   └── day8.py
│
└── E-Commerce-React-App/
    ├── backend/
    │   └── app/
    │       ├── main.py
    │       ├── database.py
    │       └── routers/
    │           └── auth.py
    ├── public/
    ├── src/
    │   ├── app/
    │   ├── components/
    │   ├── features/
    │   ├── pages/
    │   ├── routes/
    │   └── services/
    ├── package.json
    └── shopease.sql
```

## Getting Started

### Prerequisites

Install the following tools before running the project:

- Python 3.12 (or a compatible Python version)
- Node.js and npm
- MySQL Server
- Git

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

```bash
cd PFS-006-Backend
```

### 2. Set Up Python Environment

```bash
python -m venv venv
```

Activate the environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the backend dependencies required by the application:

```bash
pip install fastapi uvicorn mysql-connector-python python-dotenv pydantic pwdlib email-validator
```

### 3. Configure MySQL

1. Start your MySQL server.
2. Create the database required by the application.
3. Execute the SQL setup script in `E-Commerce-React-App/shopease.sql` if it contains the schema and tables for your setup.
4. Create your own `.env` file in `E-Commerce-React-App/backend/`.

Use the following variable names and provide your own local values:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=your_database_name

SMTP_HOST=your_smtp_host
SMTP_PORT=your_smtp_port
SMTP_USER=your_email
SMTP_APP_PASSWORD=your_email_app_password
OTP_SECRET=your_private_otp_secret
```

Never upload real passwords, email app passwords, or secret keys to GitHub.

### 4. Run the Backend

Open a terminal in the backend application directory:

```powershell
cd E-Commerce-React-App/backend/app
```

Run FastAPI:

```powershell
python -m uvicorn main:app --reload --port 8005
```

Open the API documentation in your browser:

```text
http://127.0.0.1:8005/docs
```

### 5. Run the Frontend

Open another terminal:

```powershell
cd E-Commerce-React-App
```

Install frontend dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the local frontend URL shown in the terminal (usually `http://localhost:5173`).

## Learning Objectives

Through this repository, I am practising:

- Building REST APIs using FastAPI
- Validating request data using Pydantic
- Working with HTTP methods and status codes
- Connecting Python applications to MySQL
- Implementing product search, filtering, sorting, and pagination
- Developing frontend pages using React
- Connecting frontend and backend APIs
- Managing application state using Redux Toolkit
- Using Git and GitHub for version control

## Author

**Ponnada Sri Vamsi**

GitHub: https://github.com/vamsiponnada12-cyber

---

This repository is part of my continuous learning and hands-on practice in Python backend and full-stack development.
