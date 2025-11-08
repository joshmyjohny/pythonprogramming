import sqlite3
try:
    # connect to the database
    connection = sqlite3.connect('joshmy_db.db')
    cursor = connection.cursor()

    # Select and print data
    cursor.execute("SELECT * FROM student")
    print("Student in the database:")
    for row in cursor.fetchall():
        print(row)
except sqlite3.Error as e:
    print(f"SQlite error: {e}")
finally:
    if connection:
        connection.close()