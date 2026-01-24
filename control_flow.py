from datetime import datetime

# If Statements
# They allow us to set conditions to execute code.
money_in_hand = 30000
concert_fee = 80000

if money_in_hand >= concert_fee:
    print("We can go to the concert!")
elif money_in_hand >= 50000:
    print("We can ask dad for some money!")
elif money_in_hand >= 30000:
    print("We can get a loan!")
else:
    print("We don't have enough money!")

# For loops
# Helps us go over linear data structures and perform operations on each of the items in them.
#nums = [i for i in range(10)]
nums = [0,1,2,3,4,5,6,7,8,9]

for number in nums:
    print(f"Number :{number}")

# Enumerate allows us to also get the index/position of an item in a list.
for number, i in enumerate(nums):
    nums[i] += 1

fruit = {"name":"Mango", "price":3000, "date-of-purchase": datetime.fromisoformat("2022-01-01")}

for key in fruit.keys():
    print(key)

for val in fruit.values():
    print(val)

for (key, val) in fruit.items():
    print(f"{key} : {val}")

print(nums)

# While Loops

command = ""

while command != f"{0}":
    com = input("What is your command?\n")
    if(com == f"{0}"):
        print("Exiting now!")
        command = com
    else:
        print(f"This is your command: {com}")
        command = com