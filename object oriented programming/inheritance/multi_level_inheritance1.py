class Course:
    def __init__(self,course_name):
        self.course_name=course_name
    def display(self):
        print(self.course_name)    
    
class Module(Course):
    def __init__(self, course_name,module_name):
        super().__init__(course_name)
        self.module_name=module_name
    def display(self):
        super().display()
        print(self.module_name)    
    

class Lesson(Module):
    def __init__(self, course_name, module_name,lesson_name):
        super().__init__(course_name, module_name)
        self.lesson_name=lesson_name
    def display(self):
        super().display()
        print(self.lesson_name)

lesson_instance=Lesson("python","oops","constroctor")
lesson_instance.display()       
lesson_instance2=Lesson("python","oops","constroctor")  
lesson_instance2.display()  
