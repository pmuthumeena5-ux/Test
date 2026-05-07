import mysql.connector
#step1
conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Meena@020620",
    database = "school_db"
)
#step2
cursor = conn.cursor()
#step 3 create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS STUDENTS(
                ID INT PRIMARY KEY,
                NAME VARCHAR(50),
                MARKS INT
                )
                """)
#Steps 4
QUERY = "INSERT INTO STUDENTS(ID,NAME,MARKS)VALUES(%s,%s,%s)"
VALUES = (1,"RAHUL",85)
cursor.execute(QUERY, VALUES)
conn.commit()
#step5 fetch data
cursor.execute("select * from students")
for row in cursor.fetchall():
    print(row)
#step6
conn.close()


