
import sqlite3
import os

DATABASE_NAME = "database.db"

def create_connection():
    """Create and return a database connection"""
    try:
        conn = sqlite3.connect(DATABASE_NAME)
        conn.execute("PRAGMA foreign_keys = ON")
        return conn
    except Exception as e:
        print("❌ Database Connection Failed:", e)
        exit()

def create_tables(cursor):
    """Create all required tables"""

    # admin table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS admin (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # STUDENTS TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # prediction table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER NOT NULL,
        study_hours REAL,
        attendance REAL,
        previous_marks REAL,
        assignments REAL,
        sleep_hours REAL,
        predicted_marks REAL,
        risk_level TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
    )
    """)

    cursor.execute("""
    CREATE INDEX IF NOT EXISTS idx_predictions_student
    ON predictions(student_id)
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS risk_students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER NOT NULL,
        predicted_marks REAL,
        risk_level TEXT,
        flagged_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
    )
    """)

    cursor.execute("""
    CREATE INDEX IF NOT EXISTS idx_risk_student
    ON risk_students(student_id)
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS model_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        model_name TEXT NOT NULL,
        accuracy REAL NOT NULL,
        trained_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

def create_default_admin(cursor):
    """Create default admin if not exists"""
    try:
        cursor.execute("SELECT * FROM admin WHERE username = ?", ("admin",))
        existing_admin = cursor.fetchone()

        if not existing_admin:
            cursor.execute("""
                INSERT INTO admin (username, password)
                VALUES (?, ?)
            """, ("admin", "admin123"))

            print("✅ Default Admin Created!")
            print("   Username: admin")
            print("   Password: admin123")
        else:
            print("ℹ Default Admin Already Exists")

    except Exception as e:
        print("⚠ Admin Creation Skipped:", e)

def main():
    print("🚀 Setting Up Database...\n")

    conn = create_connection()
    cursor = conn.cursor()

    create_tables(cursor)

    conn.commit()
    conn.close()

    print("\n🎉 Full Database Setup Completed Successfully!")
    print("Database Ready for Use ✅")

if __name__ == "__main__":
    main()