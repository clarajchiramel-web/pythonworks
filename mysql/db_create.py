from mysql import connector

#create connection object
connection=connector.connect(
    host="localhost",
    user="root",
    password="Password@123",
    database="py_db"
)

print("connection success")


