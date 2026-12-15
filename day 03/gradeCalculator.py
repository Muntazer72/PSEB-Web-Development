
subj1 = float(input("Enter Your English Marks: "))
subj2 = float(input("Enter Your Maths Marks: "))
subj3 = float(input("Enter Your Computer Marks: "))

if (0 < subj1 > 100 or 0 < subj2 > 100 or 0 < subj3 > 100):
    print("Please enter marks between 0 and 100")

else:
    total = subj1 + subj2 + subj3
    percent = (total / 300) * 100

    print("Total:", total, "/ 300")
    print(f"Percentage: {percent:.2f} %")

    if percent >= 90:
        print("Grade: A+")
        print("Excellent!")
    elif percent >= 80:
        print("Grade: A")
    elif percent >= 60:
        print("Grade: B")
    elif percent >= 40:
        print("Grade: C")
    else:
        print("Grade: Fail")
