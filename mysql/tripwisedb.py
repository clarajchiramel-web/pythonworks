from mysql import connector

#step 1 create connection object
connection=connector.connect(
    host="localhost",
    user="root",
    password="Password@123",
    database="tripwise_db"
)

#step 2 create a cursor object
cursor=connection.cursor()

#step 3 query created
query="""
create table user(
id int primary key auto_increment,
name varchar(100)not null,
email varchar(100) not null unique,
password varchar(100) not null

)
"""
cursor.execute(query)

cursor.close()
connection.close

