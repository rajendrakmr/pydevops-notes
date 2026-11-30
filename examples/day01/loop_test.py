for i in range(5):
    env = input("Enter the enviroment: ") #taking input from user
    print("The user input variable is: ",env)

    if env =="prd":
        print("Don't deploy in friday")
    elif env=="stg":
        print("take backup & Test well")
    else:
        print("Safe to deploy any day")


# for i in range(122):
#     print(i)