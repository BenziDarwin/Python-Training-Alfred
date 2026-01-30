from functions_and_errors import check_password

correct = False
while correct == False:
    pwd = input("Enter your password:\n")
    try:
        result = check_password(pwd)
        print(result)
        correct = True
    except PermissionError as pe:
        print(pe)