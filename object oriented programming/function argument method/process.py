# (*) add takes any number of arguments in tuple
# (**) takes any number of arguments in dictionary

def add(*argu):
    print(sum(argu))
add(10,20)
add(10,20,30) 
add(10,20,30,40)   


def display_person(**kwargs):
    print(kwargs)

display_person(name="clara",age=22,n_place="thrissur",w_place="thrissur")    