# Password Strength Analyzer & Breach Checker

A Python-based cybersecurity tool that evaluates password strength using entropy calculations, detects weak password patterns, checks whether a password has appeared in known data breaches using the Have I Been Pwned (HIBP) API, and maintains audit logs in a MySQL database.

## Features

- Evaluates password strength based on:
  - Length
  - Uppercase letters
  - Lowercase letters
  - Numbers
  - Special characters
- Calculates password entropy to estimate resistance against brute-force attacks.
- Detects commonly used weak passwords and repetitive patterns.
- Integrates with the Have I Been Pwned Password API using the k-anonymity model.
- Checks whether a password has appeared in known data breaches.
- Stores analysis results in a MySQL database.
- Generates security recommendations for improving password security.

## Technologies Used

- Python
- MySQL
- Requests Library
- MySQL Connector
- SHA-1 Hashing
- Have I Been Pwned API

## Project Structure

```text
PasswordAnalyzer/
│
├── main.py
├── entropy.py
├── breach_checker.py
├── database.py
├── report.py
└── requirements.txt
```

## System Workflow

1. User enters a password.
2. Password entropy is calculated.
3. Strength category is determined.
4. Common password patterns are detected.
5. Password breach status is checked using the HIBP API.
6. Results are stored in MySQL.
7. Security recommendations are generated.
8. Final report is displayed to the user.

## Database Schema

### Create Database

```sql
CREATE DATABASE password_analyzer;
```

### Create Table

```sql
CREATE TABLE audit_logs(
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp DATETIME,
    entropy FLOAT,
    strength VARCHAR(20),
    breach_status VARCHAR(20)
);
```

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/password-strength-analyzer.git
cd password-strength-analyzer
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure MySQL

Update the credentials in `database.py`:

```python
host="localhost"
user="root"
password="your_password"
database="password_analyzer"
```

### Run Application

```bash
python main.py
```

## Example Output

```text
========================================
PASSWORD SECURITY REPORT
========================================

Entropy Score : 65.55
Strength      : Strong
Breach Status : Safe

Recommendations:
- Increase password length.
```

## Security Concepts Implemented

- Password Entropy Analysis
- SHA-1 Hashing
- k-Anonymity Privacy Model
- Breach Detection
- Secure Password Evaluation
- Database Audit Logging

## Future Enhancements

- Streamlit Web Dashboard
- Password History Analysis
- PDF Report Generation
- Email Notifications
- Multi-User Authentication
- Password Reuse Detection
- Data Visualization Dashboard
- Advanced Pattern Detection
- Integration with Additional Threat Intelligence Sources

## Learning Outcomes

This project helped strengthen understanding of:

- Cybersecurity Fundamentals
- Password Security
- API Integration
- Database Management
- Python Programming
- Secure Application Development
- Data Logging and Reporting
- Privacy-Preserving Security Mechanisms

## Author

**Aashi Agarwal**
B.Tech CSE 
DBS Global University
