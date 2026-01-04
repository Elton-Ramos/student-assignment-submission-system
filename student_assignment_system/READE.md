Project 2: Student Assignment Submission System
Project Overview

This project is a backend application that allows students to submit assignments and teachers to view and comment on them.
It is built using FastAPI, SQLAlchemy ORM, and a local PostgreSQL database, with configuration managed via environment variables, as required.

Create a `.env` file with the following content:

DATABASE_URL=postgresql://postgres:<password>@localhost:5432/student_db

🔗 API Endpoints
👨‍🎓 Student Management

POST /students/
Register a new student

👩‍🏫 Teacher Management

POST /teachers/
Register a new teacher

📄 Assignment Management

POST /assignments/
Submit an assignment (student name, subject, description, file name)

GET /assignments/
List all submitted assignments

GET /students/{name}/assignments/
View assignments submitted by a specific student

💬 Commenting System

POST /assignments/{assignment_id}/comment
Teacher adds a comment to an assignment

🧱 Data Models (ORM)

The project uses SQLAlchemy ORM models, including:

Student

Teacher

Assignment

Comments (associated with assignments)

All database interactions are handled via ORM sessions.

✅ Assignment Requirements Checklist

✔ Selected Project 2 from the document
✔ Implemented using SQLAlchemy ORM
✔ Uses local PostgreSQL database
✔ Database configured via environment variable
✔ Fully functional FastAPI backend