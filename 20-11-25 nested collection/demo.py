employees=[

    {"name":"clairin","id":121,"email":"clairin@gmail.com","salary":30000,"dept":"hr"},
    {"name":"akhil","id":122,"email":"akhil@gmail.com","salary":60000,"dept":"hr"},
    {"name":"avelin","id":123,"email":"avelin@gmail.com","salary":20000,"dept":"placement_cell"},
    {"name":"joyal","id":124,"email":"joyal@gmail.com","salary":560000,"dept":"physics"},
    {"name":"angel","id":125,"email":"angel@gmail.com","salary":40000,"dept":"science"}

]
#print all employees name
for e in employees:
    print(e.get("name"))

#list comprehension
result={e.get("name") for e in employees}    
print(result)

##print all departments in list comprehension
result=[e.get("dept") for e in employees]
print(result)

#print hr employee
result=[e.get("name") for e in employees if e.get("dept")=="hr"]
print(result)

#to get details of employee salary <50000
get_salary=[e.get("name") for e in employees if e.get("salary")<50000]
print(get_salary)

#dept count
dc={}
for e in employees:
    dept=e.get("dept")
    if dept in dc:
        dc[dept]+=1
    else:
        dc[dept]=1
print(dc)            
