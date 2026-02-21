import pymysql
from db_config import MYSQL_CONFIG


def get_conn():
    return pymysql.connect(**MYSQL_CONFIG)


def insert_student():
    name = input("Name: ")
    email = input("Email: ")
    reg = input("Reg No: ")
    course = input("Course: ")
    batch = input("Batch: ")

    q = """
    INSERT INTO students_student
    (name,email,register_number,course,batch,status,created_at,department_id)
    VALUES (%s,%s,%s,%s,%s,'Active',NOW(),1)
    """

    conn = get_conn()
    cur = conn.cursor()
    cur.execute(q,(name,email,reg,course,batch))
    conn.commit()
    conn.close()
    print("Inserted successfully")


def view_students():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id,name,register_number,course,status FROM students_student")
    for row in cur.fetchall():
        print(row)
    conn.close()


def update_student():
    sid = input("Student ID: ")
    new_course = input("New Course: ")

    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "UPDATE students_student SET course=%s WHERE id=%s",
        (new_course,sid)
    )
    conn.commit()
    conn.close()
    print("Updated")


def delete_student():
    sid = input("Student ID: ")

    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM students_student WHERE id=%s",(sid,))
    conn.commit()
    conn.close()
    print("Deleted")


def group_by_department():
    q = """
    SELECT department_id, COUNT(*)
    FROM students_student
    GROUP BY department_id
    """

    conn = get_conn()
    cur = conn.cursor()
    cur.execute(q)
    print(cur.fetchall())
    conn.close()


def join_student_achievement():
    q = """
    SELECT s.name, a.title, a.status
    FROM students_student s
    JOIN students_achievement a
    ON s.id = a.student_id
    """

    conn = get_conn()
    cur = conn.cursor()
    cur.execute(q)
    for r in cur.fetchall():
        print(r)
    conn.close()


def run_custom_query():
    q = input("Enter SQL: ")
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(q)
    print(cur.fetchall())
    conn.close()


while True:
    print("\n--- MYSQL MENU ---")
    print("1 Insert")
    print("2 View")
    print("3 Update")
    print("4 Delete")
    print("5 Group By")
    print("6 Join")
    print("7 Custom SQL")
    print("0 Exit")

    ch = input("Choice: ")

    if ch == "1": insert_student()
    elif ch == "2": view_students()
    elif ch == "3": update_student()
    elif ch == "4": delete_student()
    elif ch == "5": group_by_department()
    elif ch == "6": join_student_achievement()
    elif ch == "7": run_custom_query()
    elif ch == "0": break
