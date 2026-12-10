
from database import get_connection


def insert_employee():
    conn = get_connection()

    if conn is None:
        return

    try:
        cursor = conn.cursor()

        employees = [
            ("Rahul Sharma", 25, "IT", 45000, "2024-01-15"),
            ("Priya Verma", 28, "HR", 52000, "2023-06-10"),
            ("Aman Gupta", 30, "Finance", 60000, "2022-03-20"),
            ("Neha Singh", 24, "Marketing", 40000, "2024-08-01"),
            ("Rohit Kumar", 27, "IT", 55000, "2023-11-12"),
            ("Anjali Mehta", 29, "Sales", 48000, "2022-09-05"),
            ("Karan Malhotra", 32, "Finance", 70000, "2021-05-18"),
            ("Sneha Jain", 26, "HR", 46000, "2024-02-14"),
            ("Vikas Yadav", 31, "IT", 65000, "2022-12-01"),
            ("Pooja Sharma", 23, "Marketing", 38000, "2024-09-10")
        ]

        cursor.executemany("""
            INSERT INTO employees
            (name, age, department, salary, joining_date)
            VALUES (%s, %s, %s, %s, %s)
        """, employees)

        conn.commit()

        print("10 Employees Inserted Successfully!")

        cursor.close()

    except Exception as e:
        conn.rollback()
        print("Error:", e)

    finally:
        conn.close()


if __name__ == "__main__":
    insert_employee()
