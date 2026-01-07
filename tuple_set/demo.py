"""
collection tuple methods:()
    def index(value)
    def count(value)
     
"""
status=("pending","completed","in-progress")

print(status.index("completed"))
print(status.count("pending"))

tp=(10,)
print(type(tp))#should add coma only 1 digit otherwise it consideres as int.only in case of tuple