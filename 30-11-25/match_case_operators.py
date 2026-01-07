num1=int(input("enter num1"))
num2=int(input("enter num2"))
operators =input("enter operations u want to perform +for add - sub *  multi /  division")

match operators:
    case "+":
        print("addition",num1+num2)

    case "-":
        print("subtract",num1-num2)

    case "*":
        print("muliply",num1*num2) 

    case "/":
        print("divisible",num1/num2)  
                 
    case _:
        print("invalid")    