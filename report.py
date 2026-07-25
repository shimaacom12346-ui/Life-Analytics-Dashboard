import subprocess
import os


REPORT_FILE = "Life_Analytics_Dashboard.xlsx"


def create_report():

    # تشغيل ملف الداشبورد لإنشاء التقرير
    subprocess.run(
        ["py", "dashboard.py"]
    )


    if os.path.exists(REPORT_FILE):

        return REPORT_FILE

    else:

        return None



if __name__ == "__main__":

    file = create_report()

    if file:

        print("✅ Report Ready")

    else:

        print("❌ Report Not Created")