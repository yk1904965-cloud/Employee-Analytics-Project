
from src.database import get_connection
import pandas as pd
import numpy as np


def analyze_employees():

    conn = get_connection()

    if conn is None:
        return

    try:
        # Fetch data from PostgreSQL
        df = pd.read_sql("SELECT * FROM employees", conn)

        # Export CSV
        df.to_csv("employee_data.csv", index=False)

        # Department analysis
        department_data = (
            df.groupby("department")
            .agg(
                employee_count=("employee_id", "count"),
                average_salary=("salary", "mean")
            )
            .reset_index()
        )

        department_data["average_salary"] = (
            department_data["average_salary"].round(2)
        )

        # Salary analysis
        salary_data = pd.DataFrame({
            "Metric": [
                "Average Salary",
                "Highest Salary",
                "Lowest Salary",
                "Salary Standard Deviation"
            ],
            "Value": [
                df["salary"].mean(),
                df["salary"].max(),
                df["salary"].min(),
                np.std(df["salary"])
            ]
        })

        salary_data["Value"] = salary_data["Value"].round(2)

        # Excel report with three sheets
        with pd.ExcelWriter(
            "Employee_Analytics_Report.xlsx",
            engine="openpyxl"
        ) as writer:

            df.to_excel(
                writer,
                sheet_name="Employee Data",
                index=False
            )

            department_data.to_excel(
                writer,
                sheet_name="Department Analysis",
                index=False
            )

            salary_data.to_excel(
                writer,
                sheet_name="Salary Analysis",
                index=False
            )

        print("\nCSV file created successfully!")
        print("Excel report created successfully!")

        print("\n========== EMPLOYEE ANALYTICS ==========")

        print("Total Employees:", len(df))
        print("Average Salary:", round(df["salary"].mean(), 2))

        highest = df.loc[df["salary"].idxmax()]
        print("\nHighest Paid Employee:")
        print(highest[["name", "department", "salary"]])

        lowest = df.loc[df["salary"].idxmin()]
        print("\nLowest Paid Employee:")
        print(lowest[["name", "department", "salary"]])

        print("\nDepartment-wise Employees:")
        print(df["department"].value_counts())

        print("\nDepartment-wise Average Salary:")
        print(df.groupby("department")["salary"].mean().round(2))

        print("\n========== ANALYSIS COMPLETED ==========")

    except Exception as e:
        print("Analysis Error:", e)

    finally:
        conn.close()


if __name__ == "__main__":
    analyze_employees()
