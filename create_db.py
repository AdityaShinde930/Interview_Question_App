import sqlite3 

conn = sqlite3.connect("questions.db") # opens or creates the file

cursor = conn.cursor()


cursor.execute("""  # creates table named question
CREATE TABLE IF NOT EXISTS questions(
id INTEGER PRIMARY KEY AUTOINCREMENT,
subject TEXT,
topic TEXT,
question TEXT
)
""")
# old questions remove
cursor.execute("DELETE FROM questions")

ds_questions = [

("DS","Array","What is Array in Data Structure?"),
("DS","Array","Difference between Array and Linked List?"),
("DS","Array","What are advantages of Array?"),
("DS","Array","What are disadvantages of Array?"),
("DS","Array","How to find largest element in Array?"),

("DS","Linked List","What is Linked List?"),
("DS","Linked List","Types of Linked List?"),
("DS","Linked List","Difference between Singly and Doubly Linked List?"),
("DS","Linked List","Difference between Array and Linked List?"),
("DS","Linked List","How to reverse a Linked List?"),
("DS","Linked List","How to detect loop in Linked List?"),
("DS","Linked List","What is Circular Linked List?"),

("DS","Stack","What is Stack?"),
("DS","Stack","Explain Stack operations."),
("DS","Stack","Applications of Stack?"),
("DS","Stack","Difference between Stack and Queue?"),

("DS","Queue","What is Queue?"),
("DS","Queue","Types of Queue?"),
("DS","Queue","What is Circular Queue?"),
("DS","Queue","Applications of Queue?"),

("DS","Tree","What is Tree Data Structure?"),
("DS","Tree","What is Binary Tree?"),
("DS","Tree","Difference between Binary Tree and Binary Search Tree?"),
("DS","Tree","Explain Tree Traversal."),
("DS","Tree","What is Height of Tree?"),

("DS","Graph","What is Graph Data Structure?"),
("DS","Graph","Types of Graph?"),
("DS","Graph","Difference between BFS and DFS?"),
("DS","Graph","Applications of Graph?"),

("DS","Sorting","What is Sorting?"),
("DS","Sorting","Explain Bubble Sort."),
("DS","Sorting","Explain Selection Sort."),
("DS","Sorting","Explain Insertion Sort."),
("DS","Sorting","Difference between Merge Sort and Quick Sort?"),

("DS","Searching","What is Searching?"),
("DS","Searching","Explain Linear Search."),
("DS","Searching","Explain Binary Search."),
("DS","Searching","Difference between Linear and Binary Search?"),

("DS","Hashing","What is Hashing?"),
("DS","Hashing","What is Hash Table?"),
("DS","Hashing","Explain Collision in Hashing."),

("DS","Complexity","What is Time Complexity?"),
("DS","Complexity","What is Space Complexity?"),
("DS","Complexity","Explain Big O Notation."),
("DS","Complexity","Difference between O(n) and O(log n)?"),

("DS","Recursion","What is Recursion?"),
("DS","Recursion","Advantages of Recursion?")
]

os_questions = [

("OS","Process","What is Process in Operating System?"),
("OS","Process","Difference between Process and Program?"),
("OS","Process","What is Process State?"),
("OS","Process","Explain Process Control Block (PCB)."),
("OS","Process","What is Context Switching?"),

("OS","Thread","What is Thread?"),
("OS","Thread","Difference between Process and Thread?"),
("OS","Thread","Advantages of Multithreading?"),
("OS","Thread","What is User Level Thread?"),
("OS","Thread","What is Kernel Level Thread?"),

("OS","CPU Scheduling","What is CPU Scheduling?"),
("OS","CPU Scheduling","Types of CPU Scheduling Algorithms?"),
("OS","CPU Scheduling","Explain FCFS Scheduling."),
("OS","CPU Scheduling","Explain Round Robin Scheduling."),
("OS","CPU Scheduling","Explain Priority Scheduling."),

("OS","Deadlock","What is Deadlock?"),
("OS","Deadlock","Conditions required for Deadlock?"),
("OS","Deadlock","Deadlock Prevention vs Avoidance?"),
("OS","Deadlock","What is Banker's Algorithm?"),
("OS","Deadlock","How to detect Deadlock?"),

("OS","Memory Management","What is Memory Management?"),
("OS","Memory Management","What is Paging?"),
("OS","Memory Management","What is Segmentation?"),
("OS","Memory Management","Difference between Paging and Segmentation?"),
("OS","Memory Management","What is Virtual Memory?"),

("OS","File System","What is File System?"),
("OS","File System","Types of File System?"),
("OS","File System","What is File Allocation?"),
("OS","File System","What is Directory Structure?"),
("OS","File System","Explain File Permissions."),

("OS","Synchronization","What is Process Synchronization?"),
("OS","Synchronization","What is Critical Section?"),
("OS","Synchronization","What is Semaphore?"),
("OS","Synchronization","What is Mutex?"),
("OS","Synchronization","Difference between Mutex and Semaphore?"),

("OS","Memory","What is Cache Memory?"),
("OS","Memory","Difference between RAM and ROM?"),
("OS","Memory","What is Thrashing?"),
("OS","Memory","What is Page Fault?"),

("OS","Operating System Basics","What is Operating System?"),
("OS","Operating System Basics","Types of Operating System?"),
("OS","Operating System Basics","Functions of Operating System?"),
("OS","Operating System Basics","Kernel vs Shell difference?"),

("OS","Security","What is Authentication?"),
("OS","Security","What is Authorization?"),
("OS","Security","What is Malware?"),

("OS","Booting","What is Booting Process?"),
("OS","Booting","Types of Booting?"),

("OS","System Calls","What are System Calls?")
]

db_questions = [

("Database","Basics","What is Database?"),
("Database","Basics","What is DBMS?"),
("Database","Basics","Difference between DBMS and RDBMS?"),
("Database","Basics","Advantages of DBMS?"),
("Database","Basics","What are the types of Database?"),

("Database","SQL","What is SQL?"),
("Database","SQL","Types of SQL Commands?"),
("Database","SQL","Difference between DDL and DML?"),
("Database","SQL","Difference between DELETE DROP and TRUNCATE?"),
("Database","SQL","What is SELECT statement?"),

("Database","Keys","What is Primary Key?"),
("Database","Keys","What is Foreign Key?"),
("Database","Keys","Difference between Primary Key and Foreign Key?"),
("Database","Keys","What is Candidate Key?"),
("Database","Keys","What is Composite Key?"),

("Database","Normalization","What is Normalization?"),
("Database","Normalization","Why is Normalization used?"),
("Database","Normalization","Explain 1NF."),
("Database","Normalization","Explain 2NF."),
("Database","Normalization","Explain 3NF."),

("Database","Joins","What is Join in SQL?"),
("Database","Joins","Types of Joins?"),
("Database","Joins","Explain INNER JOIN."),
("Database","Joins","Explain LEFT JOIN."),
("Database","Joins","Explain RIGHT JOIN."),
("Database","Joins","Difference between INNER JOIN and OUTER JOIN?"),

("Database","Transaction","What is Transaction?"),
("Database","Transaction","What are ACID Properties?"),
("Database","Transaction","Explain Atomicity."),
("Database","Transaction","Explain Consistency."),
("Database","Transaction","Explain Isolation."),
("Database","Transaction","Explain Durability."),

("Database","Indexing","What is Index in Database?"),
("Database","Indexing","Advantages of Indexing?"),
("Database","Indexing","Disadvantages of Indexing?"),

("Database","Views","What is View?"),
("Database","Views","Difference between Table and View?"),

("Database","Stored Procedure","What is Stored Procedure?"),
("Database","Stored Procedure","Advantages of Stored Procedure?"),

("Database","Constraints","What are Constraints?"),
("Database","Constraints","Types of Constraints?"),
("Database","Constraints","What is NOT NULL Constraint?"),

("Database","Query","What is Subquery?"),
("Database","Query","What is Nested Query?"),
("Database","Query","Difference between WHERE and HAVING?"),

("Database","Performance","What is Query Optimization?"),
("Database","Performance","What is Database Scaling?")
]

python_questions = [

("Python","Basics","What is Python?"),
("Python","Basics","What are the features of Python?"),
("Python","Basics","Why is Python called an interpreted language?"),
("Python","Basics","What are Python data types?"),
("Python","Basics","Difference between Compiler and Interpreter?"),

("Python","Variables","What is Variable in Python?"),
("Python","Variables","What are local and global variables?"),
("Python","Variables","What is Dynamic Typing?"),
("Python","Variables","What is Type Casting?"),

("Python","Strings","What is String in Python?"),
("Python","Strings","Difference between List and String?"),
("Python","Strings","Explain String slicing."),
("Python","Strings","What are String methods?"),

("Python","List","What is List in Python?"),
("Python","List","Difference between List and Tuple?"),
("Python","List","Explain List operations."),
("Python","List","Difference between append and extend?"),

("Python","Tuple","What is Tuple?"),
("Python","Tuple","Why Tuple is immutable?"),
("Python","Tuple","Tuple vs List difference?"),

("Python","Dictionary","What is Dictionary?"),
("Python","Dictionary","How to access dictionary values?"),
("Python","Dictionary","Dictionary vs List difference?"),

("Python","Set","What is Set in Python?"),
("Python","Set","Difference between Set and List?"),
("Python","Set","What are Set operations?"),

("Python","OOP","What is OOP in Python?"),
("Python","OOP","Explain Class and Object."),
("Python","OOP","What is Inheritance?"),
("Python","OOP","Types of Inheritance?"),
("Python","OOP","What is Polymorphism?"),
("Python","OOP","What is Encapsulation?"),
("Python","OOP","What is Abstraction?"),

("Python","Function","What is Function?"),
("Python","Function","Difference between Function and Method?"),
("Python","Function","What are Lambda Functions?"),
("Python","Function","What are *args and **kwargs?"),

("Python","Exception","What is Exception Handling?"),
("Python","Exception","Explain try and except."),
("Python","Exception","What is Finally block?"),

("Python","File Handling","What is File Handling?"),
("Python","File Handling","File opening modes in Python?"),

("Python","Module","What is Module?"),
("Python","Module","What is Package?"),

("Python","Memory","What is Garbage Collection?"),
("Python","Memory","How Python manages memory?"),

("Python","Advanced","What is Decorator?"),
("Python","Advanced","What is Iterator?")
]

java_questions = [

("Java","Basics","What is Java?"),
("Java","Basics","What are the features of Java?"),
("Java","Basics","Why Java is platform independent?"),
("Java","Basics","Difference between JDK JRE and JVM?"),
("Java","Basics","What is Bytecode in Java?"),

("Java","Variables","What are variables in Java?"),
("Java","Variables","Types of variables in Java?"),
("Java","Variables","What are data types in Java?"),

("Java","OOP","What is OOP in Java?"),
("Java","OOP","Explain Class and Object."),
("Java","OOP","What is Inheritance?"),
("Java","OOP","Types of Inheritance in Java?"),
("Java","OOP","What is Polymorphism?"),
("Java","OOP","What is Method Overloading?"),
("Java","OOP","What is Method Overriding?"),
("Java","OOP","What is Encapsulation?"),
("Java","OOP","What is Abstraction?"),

("Java","String","What is String in Java?"),
("Java","String","Difference between String and StringBuilder?"),
("Java","String","Why String is immutable?"),

("Java","Exception","What is Exception Handling?"),
("Java","Exception","Difference between Error and Exception?"),
("Java","Exception","Explain try catch block."),
("Java","Exception","Use of finally keyword?"),

("Java","Collection","What is Collection Framework?"),
("Java","Collection","Difference between Array and ArrayList?"),
("Java","Collection","Difference between List Set and Map?"),
("Java","Collection","What is HashMap?"),
("Java","Collection","What is HashSet?"),

("Java","Thread","What is Thread?"),
("Java","Thread","What is Multithreading?"),
("Java","Thread","Life cycle of Thread?"),
("Java","Thread","Difference between Process and Thread?"),

("Java","Memory","How Java manages memory?"),
("Java","Memory","What is Garbage Collection?"),
("Java","Memory","What is Heap Memory?"),

("Java","Constructor","What is Constructor?"),
("Java","Constructor","Types of Constructors?"),
("Java","Constructor","Constructor vs Method difference?"),

("Java","Interface","What is Interface?"),
("Java","Interface","Abstract Class vs Interface?"),

("Java","Access Modifier","What are Access Modifiers?"),
("Java","Access Modifier","Types of Access Modifiers in Java?"),

("Java","Keyword","Use of static keyword?"),
("Java","Keyword","Use of final keyword?"),

("Java","Database","How Java connects with Database?"),
("Java","JDBC","What is JDBC?"),

("Java","Advanced","What is Lambda Expression?"),
("Java","Advanced","What is Stream API?")
]

cursor.executemany( # inserts multiple questions at a time
"""
INSERT INTO questions(subject,topic,question)
VALUES(?,?,?)
""",
ds_questions
)

cursor.executemany(
"""
INSERT INTO questions(subject,topic,question)
VALUES(?,?,?)
""",
os_questions
)

cursor.executemany(
"""
INSERT INTO questions(subject,topic,question)
VALUES(?,?,?)
""",
db_questions
)

cursor.executemany(
"""
INSERT INTO questions(subject,topic,question)
VALUES(?,?,?)
""",
python_questions
)

cursor.executemany(
"""
INSERT INTO questions(subject,topic,question)
VALUES(?,?,?)
""",
java_questions
)

conn.commit() # saves permanently in database
conn.close() # close database

print("Questions Added Successfully")

