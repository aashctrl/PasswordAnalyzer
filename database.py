import mysql.connector
from datetime import datetime
def connect_db():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Aashi#2126",
        database="password_analyzer"
    )
    return connection
def save_log(entropy, strength, breach_status):
    conn = connect_db()
    cursor = conn.cursor()
    query = """
    INSERT INTO audit_logs
    (timestamp, entropy, strength, breach_status)
    VALUES (%s,%s,%s,%s)
    """
    values = (
        datetime.now(),
        entropy,
        strength,
        breach_status
    )
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()