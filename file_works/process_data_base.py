file_path="python-works/file_works/data_base"
fr=open(file_path,"r")

import csv
reader=csv.DictReader(fr)
data=[row for row in reader]
print(data)



#print all names
#for line in fr:
#    line=line.rstrip("\n").split(",")

    #id=list[0]
    #survived=list[1]
    #pcclass=list[2]
    #name=list[3]
    #gender=list[5]
    #age=list[6]
    #sibsp=list[7]
    #parch=list[8]
    #fare=list[10]
    #cabin=list[11]
    #embarked=list[12]

    #print(name,gender,age)

data = [
    { 
        'passengerid': '1',
        'survived': '0',
        'pclass': '3',
        'name': 'Braund, Mr. Owen Harris',
        'sex': 'male',
        'age': '22',
        'sibsp': '1',
        'parch': '0',
        'ticket': 'A/5 211171',
        'fare': '7.25',
        'cabin': '',
        'embarked': 'S'
    }
]
all_p_name=[dict.get('name')for dic in data]
print(all_p_name)

male_count=len([p for p in data if p.get("sex")=='male'])
print(male_count)

gender=[p.get("sex") for p in data ]
print(gender)
male_count=gender.count("male")
female_count=gender.count("female")
print("male count",male_count)
print("female count",female_count)

passengers_count=len(data)
print("passengers_count",passengers_count)

survived_unsurvived=[p.get("survived")for p in data]
print("survived count==",survived_unsurvived.count("1"))
print("unsurvived count==",survived_unsurvived.count("0"))

all_class=[p.get("pclass")for p in data]
print(all_class)

class_count={c:all_class.count for c in all_class}
print(class_count)