# Interview Question Assistant

An AI-powered Interview Preparation Assistant built using Python, SQLite, and Groq API.

This application helps users practice interview questions for different subjects like Data Structures, Operating System, Database, Python, and Java.

---

## Features

- Subject-wise interview questions
- Supports multiple subjects:
  - Data Structures (DS)
  - Operating System (OS)
  - Database
  - Python
  - Java

- Topic based search
- Keyword based question search
- SQLite database to store questions
- AI-generated answers using Groq API when question is not available
- Secure API key handling using environment variables

---

## Project Workflow


User
|
|-- Select Subject
|
|-- Ask Question
|
Database Search
|
|---- Question Found
| |
| Display Related Questions
|
|---- Question Not Found
|
Groq AI generates answer


---

## Project Structure


Interview_Question_App/

│
├── app.py
│ Main application file
│
├── create_db.py
│ Creates database and stores interview questions
│
├── questions.db
│ SQLite database file
│
├── requirements.txt
│ Required Python libraries
│
├── .env
│ Stores API key
│
└── .gitignore


---

## Technologies Used

- Python
- SQLite
- SQL
- Groq API
- python-dotenv

---

## Installation

Clone repository:

```bash
git clone <repository-url>

Go into project folder:

cd Interview_Question_App

Create virtual environment:

python -m venv .venv

Activate virtual environment:

Windows:

.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt
Environment Setup

Create a .env file:

GROQ_API_KEY=your_api_key_here

Add your Groq API key in place of your_api_key_here.

Create Database

Run:

python create_db.py

This will create:

questions.db

and store interview questions.

Run Application

Start the application:

python app.py
Example

Input:

Enter Subject:
Python

Ask Question:
functions

Output:

Related Questions:

1. What are Lambda Functions?
Topic: Function

If question is not found:

AI Answer:
Generated answer from Groq API
Database Design

Table: questions

Column	Description
id	Unique ID
subject	Subject name
topic	Topic name
question	Interview question

Example:

1 | Python | OOP | What is Inheritance?
Future Improvements
Add Streamlit web interface
Add login system
Add difficulty levels
Add quiz mode
Add more interview subjects
Author

Aditya Shinde