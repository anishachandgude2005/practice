from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector
import bcrypt
    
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

        hashed_password = bcrypt.hashpw(
            data.psw.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        print(hashed_password)

        query = "INSERT INTO Student(email, psw) VALUES (%s, %s)"

        cursor.execute(query, (data.email, hashed_password))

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
            "SELECT psw FROM Student WHERE email = %s ",
            (data.email,)
        )
        students=cursor.fetchone()
        if students:
            stored_password=students[0]
            entered_password = data.psw

            is_valid = bcrypt.checkpw(
                entered_password.encode("utf-8"),
                stored_password.encode("utf-8")
            )

            if is_valid:
                cursor.close()
                connection.close()
                return{"Login successfully"}
            return {"Invalid Credential"}

        
        

        