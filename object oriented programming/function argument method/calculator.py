#define class calculator with add method takes any number of parameter

class Calculator:
    def add(self,*argu):
        print(sum(argu))
add_instance=Calculator()
add_instance.add(20,20)
add_instance.add(20,30,40)
add_instance.add(100,200,300)
        