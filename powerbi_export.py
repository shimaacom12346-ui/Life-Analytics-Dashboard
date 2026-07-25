import sqlite3
import pandas as pd


DB_NAME = "life.db"

EXPORT_FILE = "life_analytics_powerbi.xlsx"



def export_data():

    conn = sqlite3.connect(DB_NAME)


    query = """
    SELECT
        date AS Date,
        day AS Day,
        category AS Category,
        activity AS Activity,
        hours AS Hours,
        rating AS Rating

    FROM activities
    """


    df = pd.read_sql_query(
        query,
        conn
    )


    conn.close()


    df.to_excel(
        EXPORT_FILE,
        index=False
    )


    print("✅ Power BI File Created")
    print(EXPORT_FILE)



if __name__ == "__main__":

    export_data()