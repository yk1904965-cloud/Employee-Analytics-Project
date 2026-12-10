
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.utils import get_column_letter


def format_excel_report():

    file_path = "Employee_Analytics_Report.xlsx"

    try:
        # Load existing Excel report
        workbook = load_workbook(file_path)

        # Styling
        header_fill = PatternFill(
            fill_type="solid",
            fgColor="1565C0"
        )

        header_font = Font(
            bold=True,
            color="FFFFFF",
            size=12
        )

        thin_border = Border(
            left=Side(style="thin", color="D9E2F3"),
            right=Side(style="thin", color="D9E2F3"),
            top=Side(style="thin", color="D9E2F3"),
            bottom=Side(style="thin", color="D9E2F3")
        )

        # Format every worksheet
        for sheet in workbook.worksheets:

            # Format header row
            for cell in sheet[1]:

                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(
                    horizontal="center"
                )
                cell.border = thin_border

            # Format all data cells
            for row in sheet.iter_rows(min_row=2):

                for cell in row:
                    cell.border = thin_border
                    cell.alignment = Alignment(
                        vertical="center"
                    )

            # Automatically adjust column widths
            for column in sheet.columns:

                max_length = 0
                column_letter = get_column_letter(
                    column[0].column
                )

                for cell in column:

                    if cell.value is not None:
                        max_length = max(
                            max_length,
                            len(str(cell.value))
                        )

                sheet.column_dimensions[
                    column_letter
                ].width = max_length + 4

            # Freeze header row
            sheet.freeze_panes = "A2"

            # Enable filters
            sheet.auto_filter.ref = sheet.dimensions

        # Save formatted workbook
        workbook.save(file_path)

        print("\nExcel report formatted successfully!")

    except FileNotFoundError:
        print("Excel report not found. Run main.py first.")

    except Exception as e:
        print("Formatting Error:", e)


if __name__ == "__main__":
    format_excel_report()
