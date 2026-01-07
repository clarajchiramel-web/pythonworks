class Animal:
    def __init__(self, name):
        self.name = name

    def sound(self):
        print(self.name, "sound")


class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)

    def sound(self):
        print(self.name, "barks")


class Cat(Animal):
    def __init__(self, name):
        super().__init__(name)

    def sound(self):
        print(self.name, "meows")


dog_instance = Dog("American Bully")
cat_instance = Cat("Persian Cat")

dog_instance.sound()
cat_instance.sound()