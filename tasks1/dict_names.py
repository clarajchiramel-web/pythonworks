#create a dic names students with keys "name","age","grade"

students={"name":"clairin","age":"22","grade":"b"}
#access value of keys print only name
print(students["name"])

#add new key value pair 
#add new kwy school with value city high school to the student dict

students["schools"]="city_high_school"
print(students)

#update a value change grade from b to a+ in the dic
if "grade" in students:
    students["grade"]="a+"
else:
    students["grade"]="b"

print(students)  

#Delete a Key Remove the "age" key from the dictionary
students.pop("age")
print(students)

# Check if Key Exists Check if the key "name" exists in the dictionary.
if "name" in students:
    print("name exist in dict",students["name"])
else:
    print("not exist")    

print(students)   

# Length of Dictionary Find the total number of key-value pairs in the dictionary.
print("Total key-value pairs:", len(students))

#Loop through Keys Print all the keys in the dictionary one by one
for k in students.keys():
    print(k)
#Loop through Values Print all the values in the dictionary one by one.
for v in students.values():
    print(v)

#Loop through Items Print both keys and values in the format: key -> value    

for k,v in students.items():
    print(k,v)

#   Nested Dictionary Create a dictionary called classroom:
classroom = {
"student1": {"name": "John", "age": 15},
"student2": {"name": "Mary", "age": 16}
}
#Print the age of "Mary".
print(classroom["student2"]["age"])
