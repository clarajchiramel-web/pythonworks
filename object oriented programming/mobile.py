class Mobile:
    name:str
    brand:str
    features:str
    price:int

    def __init__(self,name,brand,features,price):
        self.name=name
        self.brand=brand
        self.features=features
        self.price=price

    def display(self):
        print(f"name {self.name} brand {self.brand} features {self.features} price {self.price}")

mobile_instance1=Mobile("iphone","apple","clarity",650000)        
mobile_instance1.display()

mobile_instance2=Mobile("s23","samsung","picture quality",600000)
mobile_instance2.display()        