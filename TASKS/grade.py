def grade(mark):
    if mark>=90:
        return "a"
    elif mark>=75:
        return "b"
    elif mark>=50:
        return "c"
    else:
        return "fail"
    
print(grade(76))    
