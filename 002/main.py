from fastapi import FastAPI
import mysql.connector
app = FastAPI()

@app.get("/home")
def home():
    

def db_connection():
    conn = mysql.connector.connect(
        host = "localhost",
        user = 'root',
        password = 'tiger',
        database = 'student_db'
    ) 
    return conn

