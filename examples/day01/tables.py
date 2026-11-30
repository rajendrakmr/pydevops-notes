# num = int(input("enter the number you want the table for: "))

# name = input("enter the name: ")

# print(f"Hello {name}")


# for i in range(1,11):
#     print(f"{num} X {i} = {num * i}")
    
    
#real world
while True:
    num = int(input("enter the number you want the table for: "))
 
    for i in range(1,11):
        print(f"{num} X {i} = {num * i}")
    choice = input("Enter the choice (press q to quite): ")
    if choice =="q":
        break