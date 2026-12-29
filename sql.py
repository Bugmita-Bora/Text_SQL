import sqlite3

##conect
connection=sqlite3.connect("student.db")

##cretae a cursor object to insert record,create tabel and retireve 

cursor = connection.cursor()

##create the table

table_info="""
Create table Student (NAME VARCHAR(25),CLASS VARCHAR(25),SECTION VARCHAR(25),MARKS INT);

"""

cursor.execute(table_info)


## Insert some more records

cursor.execute('''INSERT INTO STUDENT VALUES('Krish','Data Science','A',90)''')
cursor.execute('''INSERT INTO STUDENT VALUES('Sudhanshu','IOT','A',100)''')
cursor.execute('''INSERT INTO STUDENT VALUES('Darius','Data Science','A',86)''')
cursor.execute('''INSERT INTO STUDENT VALUES('Vikash','DEVOPS','A',50)''')
cursor.execute('''INSERT INTO STUDENT VALUES('Dipesh','DEVOPS','A',35)''')


##display all recirds

print("The inserted records are")

data=cursor.execute('''Select * From Student''')

for row in data:
  print(row)

##close the connection

connection.commit
connection.close