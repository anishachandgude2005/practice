from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector

class StudentCreate(BaseModel):
    name:str
    email:EmailStr
    course:str
    
app=FastAPI()

@app.get("/health")
def healthcheck():
    return{
        "message":"Everything is ok"
    }

@app.get("/students")
def get_students():
        connection =mysql.connector.connect(
        host="localhost",
        user="root",
        password="Mysql@123",
        database="valueadded"
        )
    
        print("Database connected Successfully")
    
        cursor =connection.cursor(dictionary=True)
    
        cursor.execute("SELECT * FROM Student")
        students=cursor.fetchall()
    
        
    
        cursor.close()
        return students

@app.get("/students/{student_id}")
def get_students(student_id:int):
     connection=mysql.connector.connect(
          host='localhost',
          user='root',
          password='Mysql@123',
          database='valueadded'
     )
     print("Database coneected successfully")
     cursor=connection.cursor(dictionary=True)
     cursor.execute("SELECT * FROM student WHERE id=%s",(student_id,))
     student=cursor.fetchone()
     cursor.close()

     if student is None:
          return{"Error:Student not found"}
     
     return student

@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentCreate):
    connection=mysql.connector.connect(
              host='localhost',
              user='root',
              password='Mysql@123',
              database='valueadded'
         )
    cursor = connection.cursor()

    query = """
    UPDATE student
    SET name = %s, email = %s, course = %s
    WHERE id = %s
    """

    values = (
        student.name,
        student.email,
        student.course,
        student_id
    )

    cursor.execute(query, values)
    connection.commit()

    updated_rows = cursor.rowcount
    cursor.close()

    if updated_rows == 0:
        return {"error": "Student not found"}

    return {"message": "Student updated successfully"}


@app.delete("/students/{student_id}")
def delete_student(student_id:int):
     connection=mysql.connector.connect(
          host='localhost',
          user='root',
          password='Mysql@123',
          database='valueadded'
     )
     cursor=connection.cursor()
     cursor.execute("DELETE FROM Student where id=%s",(student_id,))
     connection.commit()
     
     cursor.close()
     return{"record deleted successfully"}
