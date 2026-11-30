age = int(input("enter age :"))

if age>18:
    print("you are eligible for dl:")
    if age>21:
        print("you are eligible for marrige")
    else:
        print("you are not eligible for marrige:")    
else:
    print("you are not eligible for dl:") 
    if age>16:
        print("you are eligible for Non Geared DL:")       
    else:
        print("go for cycle..")    