import sqlite3


DB_NAME = "life.db"


def create_database():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    try:
        cursor.execute(
            "ALTER TABLE activities ADD COLUMN rating INTEGER"
        )
    except:
        pass

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS activities (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        day TEXT,
        category TEXT,
        activity TEXT,
        hours REAL,
        rating INTEGER
    )
    """)


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS activities (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        date TEXT,

        day TEXT,

        category TEXT,

        activity TEXT,

        hours REAL,

        rating INTEGER

    )
    """)


    conn.commit()

    conn.close()


    print("✅ Database Ready")



def add_activity(date, day, category, activity, hours, rating):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    cursor.execute("""
    INSERT INTO activities
    (
        date,
        day,
        category,
        activity,
        hours,
        rating
    )

    VALUES (?, ?, ?, ?, ?, ?)

    """,
    (
        date,
        day,
        category,
        activity,
        hours,
        rating
    ))


    conn.commit()

    conn.close()



def get_today_summary(date):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    cursor.execute("""
    SELECT category, SUM(hours)
    FROM activities
    WHERE date = ?
    GROUP BY category
    """,
    (date,))


    result = cursor.fetchall()


    conn.close()


    return result



def get_month_summary(month):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    cursor.execute("""
    SELECT category, SUM(hours)
    FROM activities
    WHERE substr(date,1,7)=?
    GROUP BY category
    """,
    (month,))


    result = cursor.fetchall()


    conn.close()


    return result



def get_average_rating():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()


    cursor.execute("""
    SELECT AVG(rating)
    FROM activities
    WHERE rating IS NOT NULL
    """)


    result = cursor.fetchone()[0]


    conn.close()


    return result



if __name__ == "__main__":

    create_database()