import sqlite3
import pandas as pd

DB_NAME = "department_results.db"

def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    # Table for storing semester-wise course results
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no TEXT NOT NULL,
            student_name TEXT NOT NULL,
            batch TEXT NOT NULL,
            semester INTEGER NOT NULL,
            course_code TEXT NOT NULL,
            course_name TEXT NOT NULL,
            credits INTEGER NOT NULL,
            internal_marks REAL NOT NULL,
            external_marks REAL NOT NULL,
            total_marks REAL NOT NULL,
            grade TEXT NOT NULL,
            grade_point INTEGER NOT NULL,
            status TEXT NOT NULL,
            UNIQUE(roll_no, semester, course_code)
        )
    """)
    conn.commit()
    conn.close()

def calculate_grade(total_marks: float):
    """Standard 10-point University Grading Scale"""
    if total_marks >= 90:
        return "O", 10, "Pass"
    elif total_marks >= 80:
        return "A+", 9, "Pass"
    elif total_marks >= 70:
        return "A", 8, "Pass"
    elif total_marks >= 60:
        return "B+", 7, "Pass"
    elif total_marks >= 50:
        return "B", 6, "Pass"
    elif total_marks >= 40:
        return "C", 5, "Pass"
    else:
        return "F", 0, "Fail"

def insert_or_update_result(roll_no, student_name, batch, semester, course_code, course_name, credits, internal, external):
    total = round(float(internal) + float(external), 2)
    grade, gp, status = calculate_grade(total)
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO results (
            roll_no, student_name, batch, semester, course_code, 
            course_name, credits, internal_marks, external_marks, 
            total_marks, grade, grade_point, status
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(roll_no, semester, course_code) DO UPDATE SET
            student_name=excluded.student_name,
            batch=excluded.batch,
            course_name=excluded.course_name,
            credits=excluded.credits,
            internal_marks=excluded.internal_marks,
            external_marks=excluded.external_marks,
            total_marks=excluded.total_marks,
            grade=excluded.grade,
            grade_point=excluded.grade_point,
            status=excluded.status
    """, (
        roll_no.strip().upper(), student_name.strip().title(), batch.strip(),
        int(semester), course_code.strip().upper(), course_name.strip(),
        int(credits), float(internal), float(external), total, grade, gp, status
    ))
    conn.commit()
    conn.close()

def bulk_insert_dataframe(df: pd.DataFrame):
    for _, row in df.iterrows():
        insert_or_update_result(
            roll_no=str(row["roll_no"]),
            student_name=str(row["student_name"]),
            batch=str(row["batch"]),
            semester=int(row["semester"]),
            course_code=str(row["course_code"]),
            course_name=str(row["course_name"]),
            credits=int(row["credits"]),
            internal=float(row["internal_marks"]),
            external=float(row["external_marks"])
        )

def fetch_all_results() -> pd.DataFrame:
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM results", conn)
    conn.close()
    return df

def delete_record(record_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM results WHERE id = ?", (record_id,))
    conn.commit()
    conn.close()