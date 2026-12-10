
from src.analysis import analyze_employees
from visualization.charts import create_charts


def main():
    print("\nStarting Employee Analytics Project...")

    print("\n1. Running Employee Analysis...")
    analyze_employees()

    print("\n2. Generating Data Visualizations...")
    create_charts()

    print("\nEmployee Analytics Project Completed!")


if __name__ == "__main__":
    main()
