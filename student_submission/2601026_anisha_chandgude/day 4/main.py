from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector
    
class CreateStudent(BaseModel):
       email:EmailStr
       psw:str 
app=FastAPI()

@app.post("/register")
def registration(data:CreateStudent):
        connection =mysql.connector.connect(
        host="localhost",
        user="root",
        password="Mysql@123",
        database="vadded"
        )
        print("Database connected Successfully")
        cursor = connection.cursor()

        
        cursor.execute(
            "SELECT * FROM Student WHERE email = %s",
            (data.email,)
        )

        student = cursor.fetchone()

        if student:
            cursor.close()
            connection.close()
            return {"message": "Student already exists"}

        
        query = "INSERT INTO Student(email, psw) VALUES (%s, %s)"

        cursor.execute(query, (data.email, data.psw))

        connection.commit()

        cursor.close()
        connection.close()

        return {"message": "Student registered successfully"}

@app.post("/login")
def registration(data:CreateStudent):
        connection =mysql.connector.connect(
        host="localhost",
        user="root",
        password="Mysql@123",
        database="vadded"
        )
        print("Database connected Successfully")
        cursor = connection.cursor()

        
        cursor.execute(
            "SELECT * FROM Student WHERE email = %s and psw=%s",
            (data.email,data.psw)
        )

        student = cursor.fetchone()
        if student:
               cursor.close()
               connection.close()
               
               return{"Login successfully"}

        
        

        