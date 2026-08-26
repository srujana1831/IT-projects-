Exportable audit logs# IT projects - Flask app with Okta SSO and MySQL logging
 🔐 IT Projects – IAM Portal

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Flask](https://img.shields.io/badge/Flask-Framework-lightgrey)
![Okta](https://img.shields.io/badge/Okta-SSO-orange)
![MySQL](https://img.shields.io/badge/MySQL-Database-blue)
![Docker](https://img.shields.io/badge/Docker-Deployment-0db7ed)

📚 Table of Contents
Features
Tech Stack
Setup and Installation
Database Schema
Environment Variables
Security Notes
Pushing to GitHub
Screenshots

IT-projects-
Repository navigation
Code
Issues
Pull requests
IT-projects-
/templates/
srujana1831
srujana1831
3 hours ago
IT-projects-
/templates/
Name	Last commit date
..
LICENSE
3 hours ago
README.md
3 hours ago
dashboard.html
3 hours ago
login.html
3 hours ago
README.md
Enterprise Identity & Access Management (IAM) Portal
Python Flask MySQL Okta Docker License

A secure web-based Identity and Access Management portal built with Python (Flask) and Okta OAuth 2.0 / OpenID Connect, backed by a MySQL database for automated session handling and login auditing.

Future Enhancements A secure web-based Identity and Access Management portal built with Python (Flask) and *Okta OAuth 2.0 / OpenID Connect, backed by a *MySQL database for automated session handling and login auditing.
🚀 Features
Single Sign-On (SSO): Secure enterprise authentication via Okta.
Local & Social Hybrid Login: Supports both local user authentication and federated Okta SSO.
Audit & Activity Logging: Automatically tracks and records user sessions, IP addresses, and login statuses into a relational database.
Secure Routing: Protected dashboard views accessible only upon successful token validation and session creation.
🛠️ Tech Stack
Backend: Python, Flask, Authlib
Database: MySQL, MySQL Connector
Authentication: Okta OIDC / OAuth 2.0
Frontend: HTML5, CSS (Jinja2 templates)
⚙️ Setup and Installation
📑 Database Schema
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
🔑 Environment Variables
Create a .env file with values like:

bash
FLASK_SECRET_KEY=your_flask_secret
OKTA_CLIENT_ID=your_client_id
OKTA_CLIENT_SECRET=your_client_secret
OKTA_DOMAIN=https://your-okta-domain.okta.com
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=iam_portal

🔒 Security Notes
Use HTTPS in production.

Configure Okta redirect URIs securely.

Implement session expiration and CSRF protection.
1. *Clone the Repository:*
   ```bash
 git clone [https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git)
   cd "IT projects"
2.Install Dependencies:
bash
pip install flask authlib mysql-connector-python
3.Configure Database Schema:
Set up your MySQL database and ensure your database connection strings match your local environment.
4.Run the Application:
bash
python app.py
Open your browser and navigate to http://127.0.0.1:5000/.
📌 Pushing to GitHub
Once your files are ready, use these terminal commands to push your project:
git init
git add .
git commit -m "Initial commit - IAM portal with Okta SSO and MySQL logging complete"
git branch -M main
git remote add origin [https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git](https://github.com/srujana1831/YOUR_REPOSITORY_NAME.git)
git push -u origin main
🌟 Future Enhancements
Role-based access control (RBAC)

Multi-factor authentication (MFA)

Admin dashboard for user management

Exportable audit logs# IT projects - Flask app with Okta SSO and MySQL logging
 🔐 IT Projects – IAM Portal

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Flask](https://img.shields.io/badge/Flask-Framework-lightgrey)
![Okta](https://img.shields.io/badge/Okta-SSO-orange)
![MySQL](https://img.shields.io/badge/MySQL-Database-blue)
![Docker](https://img.shields.io/badge/Docker-Deployment-0db7ed)


##📜 License

This project is licensed under the MIT License.



