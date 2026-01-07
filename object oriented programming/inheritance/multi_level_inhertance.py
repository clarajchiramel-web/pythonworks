class GrandParents:
    def properties(self):
        print("50 cent of land")

class Parent(GrandParents):
    def vehicle(self):
        print("bmw")

class Child(Parent):
    def gardgets(self):
        print("iphone,ipad")

child_instance=Child()

child_instance.gardgets()
child_instance.vehicle()
child_instance.properties()