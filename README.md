# IT projects - Flask app with Okta SSO and MySQL logging
# 🔐 IT Projects – IAM Portal

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Flask](https://img.shields.io/badge/Flask-Framework-lightgrey)
![Okta](https://img.shields.io/badge/Okta-SSO-orange)
![MySQL](https://img.shields.io/badge/MySQL-Database-blue)
![Docker](https://img.shields.io/badge/Docker-Deployment-0db7ed)

---

## 📖 Overview
The **IAM Portal** is a secure Identity and Access Management system built with **Flask**, **Okta Single Sign-On**, and **MySQL**.  
It provides enterprise-grade authentication, session management, and detailed login auditing for compliance and monitoring.

---

## ✨ Features
- 🔐 **Okta SSO Integration** – seamless enterprise login  
- 📊 **Audit Logging** – track user login activity in MySQL  
- 🛡️ **Role-Based Access Control (RBAC)** – extensible for future authorization policies  
- ⚡ **Scalable Deployment** – Dockerized setup with HTTPS support
- **Secure Routing:** Protected dashboard views accessible only upon successful token validation and session creation.  

---

## 🛠️ Tech Stack
- **Backend:** Python (Flask)  
- **Authentication:** Okta SSO  
- **Database:** MySQL  
- **Deployment:** Docker, Gunicorn, Nginx  

---

## 🚀 Setup Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/srujana1831/IT-projects-.git
   cd IT-projects-

Install dependencies:

pip install -r requirements.txt

Configure environment variables:

OKTA_CLIENT_ID

OKTA_CLIENT_SECRET

MYSQL_URI

Run locally:

flask run

##🗄️ Database Schema

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    auth_provider ENUM('local','okta') DEFAULT 'local',
    status ENUM('active','inactive') DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE login_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    ip_address VARCHAR(45),
    status ENUM('success','failure'),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

users – stores user details

login_logs – records login attempts with timestamps

##📦 Deployment Notes

Use Gunicorn + Nginx for production

Enable HTTPS for secure communication

Optional: Docker Compose for containerized deployment

##👨‍💻 Author

Copyright Holder: [Srujana]

Developed by Srujana (Code Writer)

##📜 License

This project is licensed under the MIT License.



