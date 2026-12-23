# We import the FastAPI class from the FastAPI package.
from fastapi import FastAPI, HTTPException
import mysql.connector
from pydantic import BaseModel
'''
Here, we create an instance of the FastAPI class.
This app object will be used to define all our API endpoints.
'''
class Student(BaseModel):
    name: str
    email: str
    course: str

class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    course: str | None = None
    
app = FastAPI()
#This app object will be used to define all our API endpoints.
@app.get("/")
def home():
    return {"message" : "Welcome To Sumit Club"}

@app.get("/health")
def health_check():
    try:
        conn = get_db_connection()
            
        if conn.is_connected():
            conn.close()
            return {
                'Stauts' : 'Success',
                'message' : 'Mysql Connected Successfullyy'
            }
    except mysql.connector.Error as error:
        return{
            'error' : '404',
            'message': str(error)
        }

def get_db_connection():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password = 'tiger',
        database = 'student_db'
    )
    return conn



@app.post('/students', status_code=201)
def create_student(student: Student):
    conn = get_db_connection()
    cursor = conn.cursor()
    q = '''
    INSERT INTO STUDENTS (name, email, course)
    VALUES(%s , %s, %s )
    '''
    values = (
        student.name,
        student.email,
        student.course
    )
    cursor.execute(q,values)
    conn.commit()
    student_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return {
        "Message" : 'Student Created Successfully',
        'Student id' : student_id
    }

@app.get('/students')
def get_students():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    q = 'SELECT * FROM students'
    cursor.execute(q)
    student = cursor.fetchall()
    cursor.close()
    conn.close()
    return {
        'Students' : student
    }

@app.get("/students/{student_id}")
def get_student(student_id: int):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = "SELECT * FROM students WHERE id = %s"

    cursor.execute(query, (student_id,))

    student = cursor.fetchone()

    cursor.close()
    connection.close()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    conn = get_db_connection()
    cursor = conn.cursor()
    q = """
        UPDATE students
        SET name = %s, email = %s, course = %s
        WHERE id = %s
    """

    v = (
        student.name,
        student.email,
        student.course,
        student_id
    )

    cursor.execute(q, v)

    conn.commit()

    updated_rows = cursor.rowcount

    cursor.close()
    conn.close()

    if updated_rows == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student updated successfully"
    }
    
    
@app.patch("/students/{student_id}")
def patch_student(student_id: int, student: StudentUpdate):

    connection = get_db_connection()
    cursor = connection.cursor()

    # Check whether the student exists
    cursor.execute(
        "SELECT * FROM students WHERE id = %s",
        (student_id,)
    )

    existing_student = cursor.fetchone()
    
    if existing_student is None:
        cursor.close()
        connection.close()

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Update name if provided
    if student.name is not None:
        cursor.execute(
            "UPDATE students SET name = %s WHERE id = %s",
            (student.name, student_id)
        )

    # Update email if provided
    if student.email is not None:
        cursor.execute(
            "UPDATE students SET email = %s WHERE id = %s",
            (student.email, student_id)
        )

    # Update course if provided
    if student.course is not None:
        cursor.execute(
            "UPDATE students SET course = %s WHERE id = %s",
            (student.course, student_id)
        )

    connection.commit()

    cursor.close()
    connection.close()

    return {
        "message": "Student details updated successfully"
    }
    
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    conn = get_db_connection()
    cursor = conn.cursor()

    q = "DELETE FROM students WHERE id = %s"

    cursor.execute(q, (student_id,))

    conn.commit()

    deleted_rows = cursor.rowcount

    cursor.close()
    conn.close()

    if deleted_rows == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully"
    }