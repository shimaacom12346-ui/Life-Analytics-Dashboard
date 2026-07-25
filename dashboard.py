import sqlite3
import pandas as pd

from openpyxl import load_workbook
from openpyxl.chart import PieChart, BarChart, Reference
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side


DB_NAME = "life.db"
EXCEL_FILE = "Life_Analytics_Dashboard.xlsx"



def create_dashboard():

    conn = sqlite3.connect(DB_NAME)


    data = pd.read_sql_query(
        """
        SELECT
            date AS Date,
            day AS Day,
            category AS Category,
            activity AS Activity,
            hours AS Hours
        FROM activities
        """,
        conn
    )


    conn.close()


    if data.empty:
        print("❌ لا توجد بيانات")
        return



    # حساب الـ KPIs

    total_hours = data["Hours"].sum()


    learning_hours = data[
        data["Category"] == "📚 تعلم وتطوير"
    ]["Hours"].sum()


    spiritual_hours = data[
        data["Category"] == "🕌 روحانيات"
    ]["Hours"].sum()



    best_category = (
        data.groupby("Category")["Hours"]
        .sum()
        .idxmax()
    )



    summary = (
        data.groupby("Category")["Hours"]
        .sum()
        .reset_index()
    )



    with pd.ExcelWriter(
        EXCEL_FILE,
        engine="openpyxl"
    ) as writer:


        data.to_excel(
            writer,
            sheet_name="Activities",
            index=False
        )


        summary.to_excel(
            writer,
            sheet_name="Dashboard",
            index=False,
            startrow=8
        )



    wb = load_workbook(EXCEL_FILE)

    ws = wb["Dashboard"]



    # العنوان

    ws["A1"] = "📊 Life Analytics Dashboard"

    ws["A1"].font = Font(
        bold=True,
        size=20
    )



    # KPI Cards

    ws["A3"] = "⏱ Total Hours"
    ws["B3"] = total_hours


    ws["D3"] = "📚 Learning Hours"
    ws["E3"] = learning_hours


    ws["G3"] = "🕌 Spiritual Hours"
    ws["H3"] = spiritual_hours


    ws["A5"] = "🔥 Best Category"
    ws["B5"] = best_category



    for cell in [
        "A3","D3","G3",
        "A5"
    ]:

        ws[cell].font = Font(
            bold=True
        )

        ws[cell].fill = PatternFill(
            "solid",
            fgColor="4F81BD"
        )



    for column in ws.columns:

        max_length = 0

        letter = column[0].column_letter

        for cell in column:

            if cell.value:
                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        ws.column_dimensions[
            letter
        ].width = max_length + 3



    # تنسيق جدول الملخص

    for cell in ws[9]:

        cell.font = Font(
            bold=True
        )



    # Pie Chart

    pie = PieChart()

    labels = Reference(
        ws,
        min_col=1,
        min_row=9,
        max_row=8 + len(summary)
    )


    values = Reference(
        ws,
        min_col=2,
        min_row=9,
        max_row=8 + len(summary)
    )


    pie.add_data(
        values,
        titles_from_data=True
    )

    pie.set_categories(labels)

    pie.title = "Time Distribution"


    ws.add_chart(
        pie,
        "D12"
    )



    # Bar Chart

    bar = BarChart()

    bar.add_data(
        values,
        titles_from_data=True
    )

    bar.set_categories(labels)

    bar.title = "Hours By Category"


    ws.add_chart(
        bar,
        "D28"
    )



    wb.save(EXCEL_FILE)


    print("✅ Professional Dashboard Created")



if __name__ == "__main__":
    create_dashboard()