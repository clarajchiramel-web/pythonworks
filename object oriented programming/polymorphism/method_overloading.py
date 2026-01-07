"""
MethodOverLoading:(not supported in python)
same method name different number of parameters with in a class
"""

class Calculator:
    def add(self,n1,n2):
        print(n1+n2)
    def add(self,n1,n2,n3):
        print(n1+n2+n3)
    def add(self,n1,n2,n3,n4):
        print(n1+n2+n3+n4)

class_instance=Calculator()
class_instance.add(100,200,300,400)    #only last one should be called in python.            