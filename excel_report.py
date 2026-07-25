import sqlite3
import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


DB_NAME = "life.db"
EXCEL_FILE = "life_report.xlsx"


def style_sheet(ws):

    for cell in ws[1]:
        cell.font = Font(bold=True)
        cell.fill = PatternFill(
            "solid",
            fgColor="4F81BD"
        )
        cell.alignment = Alignment(
            horizontal="center"
        )

    for column in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)

        for cell in column:
            if cell.value:
                max_length = max(max_length, len(str(cell.value)))

        ws.column_dimensions[column_letter].width = max_length + 3

    ws.freeze_panes = "A2"


def export_to_excel():

    conn = sqlite3.connect(DB_NAME)

    activities = pd.read_sql_query(
        """
        SELECT
            date AS Date,
            day AS Day,
            category AS Category,
            activity AS Activity,
            hours AS Hours
        FROM activities
        ORDER BY date
        """,
        conn
    )

    summary = pd.read_sql_query(
        """
        SELECT
            category AS Category,
            SUM(hours) AS "Total Hours"
        FROM activities
        GROUP BY category
        """,
        conn
    )

    conn.close()

    print("Activities:")
    print(activities)

    print("Summary:")
    print(summary)

    with pd.ExcelWriter(EXCEL_FILE, engine="openpyxl") as writer:

        activities.to_excel(
            writer,
            sheet_name="Activities",
            index=False
        )

        summary.to_excel(
            writer,
            sheet_name="Monthly Summary",
            index=False
        )


        for sheet in writer.book.worksheets:
            style_sheet(sheet)


    print("✅ Excel Report Created")


if __name__ == "__main__":
    export_to_excel()