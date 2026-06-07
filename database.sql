CREATE DATABASE password_analyzer;
CREATE TABLE password_analyzer.audit_logs(
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp DATETIME,
    entropy FLOAT,
    strength VARCHAR(20),
    breach_status VARCHAR(20)
);
SELECT * FROM password_analyzer.audit_logs;