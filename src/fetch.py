
from database import get_connection
import pandas as pd


def fetch_employees():

    conn = get_connection()

    if conn is None:
        return

    try:
        query = "SELECT * FROM employees"

        df = pd.read_sql(query, conn)

        print("\nEMPLOYEE RECORDS")
        print(df)

        print("\nTotal Employees:", len(df))

    except Exception as e:
        print("Error:", e)

    finally:
        conn.close()


if __name__ == "__main__":
    fetch_employees()
