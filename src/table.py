
from database import get_connection


def create_employee_table():
    conn = get_connection()

    if conn is None:
        return

    try:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                employee_id SERIAL PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                age INTEGER,
                department VARCHAR(100),
                salary NUMERIC(10, 2),
                joining_date DATE
            );
        """)

        conn.commit()

        print("Employee table created successfully!")

        cursor.close()

    except Exception as e:
        print("Error:", e)

    finally:
        conn.close()


if __name__ == "__main__":
    create_employee_table()
