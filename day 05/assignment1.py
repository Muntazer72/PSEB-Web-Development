def check_password(pw):
    if len(pw) < 8:
        return "Weak"
    else:
        has_digit = False
        has_upper = False
        has_special = False
        
        for ch in pw:
            if ch.isdigit():
                has_digit = True
            if ch.isupper():
                has_upper = True
            if ch in "!@#$%^&*":
                has_special = True
                
        if has_digit and has_upper and has_special:
            return "Strong"
        else:
            return "Medium"

# Test calls
print(check_password("abc"))           # Weak
print(check_password("Pakistan"))      # Medium
print(check_password("Pakistan2026"))  # Medium
print(check_password("Pakistan2026!")) # Strong