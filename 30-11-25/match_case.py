option =int(input("press 1 for tea 2 for coffee 3 for without sugar"))#3

match option:

    case 1:
        print("choose tea")

    case 2:
        print("choose coffee")
        
    case 3:
        print("choose without")

    case _:
        print("invalid")        
