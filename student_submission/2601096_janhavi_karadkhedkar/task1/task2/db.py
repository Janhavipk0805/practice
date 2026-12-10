import mysql.connector

connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="practice"

)

print("db connected")

cursor=connection.cursor()

query="""
insert into student(name,email,cource) values(%s,%s,%s)"""

values=("janhavi","janhavi@gmail.com","MCA")

cursor.execute(query,values)
connection.commit()
print("student update4d")