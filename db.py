import sqlite3

def get
conn=sqlite3.connect('student.db')
cursor=conn.cursor()



cursor.execute('''
            create table if  not  exists students (
                id  integer primary key autoincrement,
                name text not null,
                age integer,
                course text 
            )
            ''')
conn.commit()

def create_students(name,age,course):
    cursor.execute("insert into students (name,age,course)values(?,?,?)",(name,age,course))
    conn.commit()
    print("students added !!") 
    
def read_students():
    cursor.execute("select * from students")
    rows=cursor.fetchall()
    for row in rows :
    print("row")
    

def update_students(student_id,new_age):
    cursor.execute("Update students set age=? where id=?",(new_age,student_id))
    conn.commit()
    print("Updated !!")
    
def Delete_students(student_id):
    cursor.execute("delete from students where id=?",(student_id))
    conn.commit()
    print("deleted")
    conn.close()