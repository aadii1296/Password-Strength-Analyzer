def check_length(password):
    if len(password) >= 12:
        return "Strong length"
    if len(password) >= 8:
        return "Good length"
    return "Weak length"

password = input("Enter Password: ")

print(check_length(password))
