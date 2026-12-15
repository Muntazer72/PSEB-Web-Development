# taking input numbers of friends,total bill as input from users add 10% service charge

bill = float(input("Bill amount: "))
friends = int(input("Friends: "))

service = bill * 10 / 100
total = bill + service
share = total / friends

print(f"Service charge: Rs {service}")
print(f"Total: Rs {total}")
print(f"Each pays: Rs {share}")
# Bonus
print(f"Rounded: Rs {round(share)}")