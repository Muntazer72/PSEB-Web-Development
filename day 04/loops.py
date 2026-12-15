# sum = 0
# for num in range(5):
#     sum+=num
# print("The sum is: ",sum)


# print("The sum is:",{sum(range(5))})
'''

data = []

while (item := input("Enter Item: ").lower()) != "done":
    if item not in data:
        data.append(item)

for idx, entry in enumerate(data, 1):
    print(f"{idx}: {entry}")


'''



# Goalamountount = 100
# amount = 0

# while amount < Goalamountount:
#     amountount_enter = int(input("Enter Your amountount: "))
    
#     if amountount_enter < 0:
#         print("Please Enter positive Number: ")
#         continue

#     amount += amountount_enter
#     # print("Please Enter the amountount: ")

# # amount+=amountount
# print(f" Your amountount {amount} is added to the Account: ")


# tup = (1,2,3)
# print(tup[0])

# Exercise no 2

data = []
item = ""
while(item != "done"):
    item = input("Enter Item: ").lower()
    if(item in data or item == "done"):
        continue
    data.append(item)

for idx , item in enumerate(data, 1):
    print(f"{idx}: {item}")

