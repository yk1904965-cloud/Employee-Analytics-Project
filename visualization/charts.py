
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from src.database import get_connection


def create_charts():

    conn = get_connection()

    if conn is None:
        return

    try:
        df = pd.read_sql("SELECT * FROM employees", conn)

        # Chart 1: Department-wise Employees
        plt.figure(figsize=(9, 5))
        sns.countplot(data=df, x="department")
        plt.title("Employees by Department")
        plt.xlabel("Department")
        plt.ylabel("Number of Employees")
        plt.tight_layout()
        plt.show()

        # Chart 2: Department-wise Average Salary
        plt.figure(figsize=(9, 5))
        sns.barplot(data=df, x="department", y="salary")
        plt.title("Average Salary by Department")
        plt.xlabel("Department")
        plt.ylabel("Salary")
        plt.tight_layout()
        plt.show()

        # Chart 3: Age Distribution
        plt.figure(figsize=(9, 5))
        sns.histplot(data=df, x="age", bins=8, kde=True)
        plt.title("Employee Age Distribution")
        plt.xlabel("Age")
        plt.ylabel("Frequency")
        plt.tight_layout()
        plt.show()

        print("All Charts Generated Successfully!")

    except Exception as e:
        print("Visualization Error:", e)

    finally:
        conn.close()


if __name__ == "__main__":
    create_charts()
