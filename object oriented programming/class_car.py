class Car:
    name:str
    brand:str
    price:int
    colour:str

    def set_car(self,name,brand,price,colour):
        self.name=name
        self.brand=brand
        self.price=price
        self.colour=colour

    def display(self):
        print(self.name,self.brand,self.price,self.colour)
        
car_instance1=Car()
car_instance2=Car()

car_instance1.set_car("belano","nexa",1000000,"blue")
car_instance2.set_car("swift","maruthi",1200000,"white")

car_instance1.display()
car_instance2.display()