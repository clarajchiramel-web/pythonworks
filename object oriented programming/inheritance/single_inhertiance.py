#eg of single inhertance
class Parent:
    def vehicle(self):
        print("passion pro")

class Child(Parent):
    def mobile(self):
        print("oppo")

child_instance=Child()

child_instance.mobile()
child_instance.vehicle()

#eg of single inhertance
class Person:
    name:str
    age:int
    gender:str

    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender
    def display(self):
        print(f"name {self.name} age {self.age} gender {self.gender}")

class Student(Person):
    rollnumber:int
    course:str

    def __init__(self, name, age, gender,rollnumber,couse):
        super().__init__(name, age, gender)
        self.rollnumber=rollnumber
        self.course=couse
    def display(self):
        super().display()
        print(f"rollnumber {self.rollnumber} course {self.course}")    
        
student_instance= Student("clairin",22,"female",123,"python")    
student_instance.display()  
            