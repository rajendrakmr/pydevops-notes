# Get the enviroment from user and print it

env = input("Enter the enviroment: ") #taking input from user
print("The user input variable is: ",env)

if env =="prd":
    print("Don't deploy in friday")
elif env=="stg":
    print("take backup & Test well")
else:
    print("Safe to deploy any day")



# a = int(input("Enter the num 1: "))
# b = int(input("Enter the num 2: "))

# print("The multiplication is: ",a*b)
# print("The addition is: ",a+b)
# print("The subtraction is: ",a-b)