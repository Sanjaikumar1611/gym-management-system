import sqlite3
from datetime import date


# Connect to the local SQLite database
conn = sqlite3.connect("gym.db")
cursor = conn.cursor()


def create_tables():

    # Plans table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS plans (
            id INTEGER PRIMARY KEY,
            plan_name TEXT,
            duration_months INTEGER,
            price REAL
        )
    """)

    # Members table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            phone TEXT,
            plan_id INTEGER,
            join_date TEXT,
            FOREIGN KEY (plan_id) REFERENCES plans(id)
        )
    """)

    # Attendance table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            member_id INTEGER,
            check_in_date TEXT,
            FOREIGN KEY (member_id) REFERENCES members(id)
        )
    """)

    conn.commit()


def add_member(name, age, phone, plan_id):

    today = str(date.today())

    cursor.execute(
        """
        INSERT INTO members
        (name, age, phone, plan_id, join_date)
        VALUES (?, ?, ?, ?, ?)
        """,
        (name, age, phone, plan_id, today)
    )

    conn.commit()

    print(f"Member '{name}' added!")


def view_members():

    # Join members with plans to display the plan name
    cursor.execute("""
        SELECT
            m.id,
            m.name,
            m.age,
            p.plan_name,
            m.join_date

        FROM members m

        JOIN plans p
            ON m.plan_id = p.id
    """)

    rows = cursor.fetchall()

    if not rows:
        print("No members yet.")
        return

    for row in rows:
        print(row)


def mark_attendance(member_id):

    today = str(date.today())

    cursor.execute(
        """
        INSERT INTO attendance
        (member_id, check_in_date)
        VALUES (?, ?)
        """,
        (member_id, today)
    )

    conn.commit()

    print("Attendance marked!")


def attendance_report():

    # LEFT JOIN includes members with zero visits
    cursor.execute("""
        SELECT
            m.name,
            COUNT(a.id) AS visits

        FROM members m

        LEFT JOIN attendance a
            ON m.id = a.member_id

        GROUP BY m.id

        ORDER BY visits DESC
    """)

    rows = cursor.fetchall()

    print("\n--- Attendance Report ---")

    for row in rows:
        print(f"  {row[0]}: {row[1]} visits")


# Create tables when the application starts
create_tables()


# Main menu
while True:

    print("\n1. Add Member")
    print("2. View Members")
    print("3. Mark Attendance")
    print("4. Report")
    print("5. Exit")

    choice = input("\nChoose: ").strip()


    if choice == "1":

        name = input("Name: ")

        age = int(input("Age: "))

        phone = input("Phone: ")

        plan_id = int(input("Plan ID: "))

        add_member(name, age, phone, plan_id)


    elif choice == "2":

        view_members()


    elif choice == "3":

        member_id = int(input("Member ID: "))

        mark_attendance(member_id)


    elif choice == "4":

        attendance_report()


    elif choice == "5":

        print("Bye!")

        conn.close()

        break


    else:

        print("Invalid choice, try again.")