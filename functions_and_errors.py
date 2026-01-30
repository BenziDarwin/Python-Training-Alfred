import math

def greet_user(name: str, time: str):
    print(f"Hello {name}, how are you {time}!")

greet_user("Alfred", "this evening")
greet_user("Benjamin", "this morning")


if  0 == 1:
    new = 123
    command = "apps"

print(new)

def command_me(request:str, exit:str):
    command = ""
    while command != f"{exit}":
        com = input(f"{request}\n")
        if(com == f"{exit}"):
            print("Exiting now!")
            command = com
        else:
            print(f"This is your command: {com}")
            command = com
    return command

command_me("What do you want to do?","apps")

# Function for math operations
def math_operations(a: float, b: float, operation: str) -> float:
    if isinstance(a, (int, float)) == False or isinstance(b, (int, float)) == False:
        raise Exception("Both a and b must be numbers.")
    
    if operation == "add":
        return  math.ceil(a + b)
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b != 0:
            return a / b
        else:
            raise ValueError("Cannot divide by zero.")
    elif operation == "area_of_a_circle":
        return 3.14 * (a ** 2)  # Here, 'a' is treated as radius
    else:
        raise ValueError("Invalid operation specified.")
 
# print(math_operations(10, None, "add"))


def check_password(password):
    correct_password = "Alfred13!"
    if password != correct_password:
        raise PermissionError("Incorrect password provided.")
    return "Access Granted!"

correct = False
while correct == False:
    pwd = input("Enter your password:\n")
    try:
        result = check_password(pwd)
        print(result)
        correct = True
    except PermissionError as au:
        print(au)