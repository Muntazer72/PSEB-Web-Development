# Ask for full name ,make a user name lowercase no spaces,plus their birth of date

# Get user inputs
full_name = input("Enter your full name: ").strip().lower()
dob = input("Enter your date of birth (DD-MM-YY): ").strip().replace("-", "")

# Split name and date into parts
parts = full_name.split()
first = parts[0]
last = parts[-1]
name = "".join(parts)

dd = dob[:2]
mm = dob[2:4]
yy = dob[4:6]

# Generate 15 username variations (max 16 characters)
suggestions = [
    name[:10] + dob,
    first[:10] + dob,
    last[:10] + dob,
    first[0] + last[:9] + dob,
    first[:9] + last[0] + dob,
    name[:12] + dd + mm,
    name[:12] + mm + yy,
    name[:12] + dd + yy,
    name[:14] + yy,
    name[:14] + dd,
    first[:12] + dd + mm,
    last[:12] + mm + yy,
    last[:6] + first[:4] + dob,
    first[0] + last[0] + dob,
    dob + name[:10]
]

# Display suggestions
print("\nAvailable Usernames:")
for i in range(15):
    print(i + 1, "-", suggestions[i])

# Let user select a username
choice = int(input("\nSelect a username (enter 1 to 15): "))
selected = suggestions[choice - 1]

print("Your selected username is:", selected)