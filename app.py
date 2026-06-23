import sqlite3 
import os
from dotenv import load_dotenv #to take api key
from groq import Groq # to use api key

load_dotenv() 

client = Groq(api_key=os.getenv("GROQ_API_KEY")) # connects groq api

def search_question(subject, question): #search in databae
    conn = sqlite3.connect("questions.db") #open
    cursor = conn.cursor() #to run query    
    cursor.execute(
    """
    SELECT question, topic
    FROM questions
    WHERE subject=?
    AND question LIKE ?
    """,
    (subject,"%" + question + "%")
    )

    result = cursor.fetchall() #takes matching record
    conn.close()
    return result

def ask_ai(question, subject):
    response = client.chat.completions.create( #req to ai modal
        model="llama-3.1-8b-instant",
        messages=[
            {
            "role":"system",
            "content":
            f"You are an interview expert. Answer only {subject} related questions."
            },
            {
            "role":"user",
            "content":question
            }
        ]
    )
    return response.choices[0].message.content # receives reply of ai

print("Interview Assistant")

subject=input("Enter Subject: ")

question=input("Ask Question: ")
data = search_question(subject, question) #search in the database

if data:
    print("\nRelated Questions:\n")
    for i,q in enumerate(data,1):
        print(i, q[0] )
        print("Topic:", q[1])

else:
    print("\nQuestion not found in database")
    print("\nAI Answer:\n")

    answer = ask_ai(question, subject)
    print(answer)