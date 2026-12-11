from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector



class StudentCreate(BaseModel):
    name:str
    email:EmailStr
    course:str

app=FastAPI()

@app.get("/health")
def healthCheck():
    return{
        "message":"Everyrhing is ok"
    }

@app.post("/insert")
def insert(data:StudentCreate):
    connection =mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mysql@123",
    database="valueadded"
    )

    print("Database connected Successfully")

    cursor =connection.cursor()

    query="""
    INSERT INTO Student(name,email,course)
    VALUES (%s,%s,%s)
    """

    values=(data.name,data.email,data.course)

    cursor.execute(query,values)

    connection.commit()

    
    return{
            "message":"Student inserted successfully",

            
    }

