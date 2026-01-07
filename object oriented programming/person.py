class Person:
    name:str
    age:int
    gender:str

    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender

    @property #no need for brackets in case we use property. 
    def get_age(self):
        print(self.age)

    def get_gender(self):
        print(self.gender)       

person_instance=Person("clara",22,"female")
person_instance.get_age
person_instance.get_gender()


        