# A program which takes a number and told that the number is even or odd
num = int(input("Enter a Number: "))
if num % 2 == 0:
    print("The number is Even")
else:
    print("The number is ODD")



# if we write in 2 lines

n = int(input("Enter a number: "))
print((n % 2 == 0 and "The number is Even") or "The number is ODD")