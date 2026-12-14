import getpass

def check_length(pw):
    return int(len(pw) >= 12)

def check_lowercase(pw):
    return int(any(c.islower() for c in pw))

def check_uppercase(pw):
    return int(any(c.isupper() for c in pw))

def check_digit(pw):
    return int(any(c.isdigit() for c in pw))

def check_symbol(pw):
    return int(any(not c.isalnum() and not c.isspace() for c in pw))

print("Welcome to PassGuard")
password = getpass.getpass("Enter your password: ")

score = (
    check_length(password)
    + check_lowercase(password)
    + check_uppercase(password)
    + check_digit(password)
    + check_symbol(password)
)

print("Password score:", score, "/ 5")

if score <= 2:
    print("Password strength: Weak")
elif score < 5:
    print("Password strength: Medium")
else:
    print("Password strength: Strong")

print("Improvement tips:")

if not check_length(password):
    print("- Use at least 12 characters.")

if not check_lowercase(password):
    print("- Add a lowercase letter.")

if not check_uppercase(password):
    print("- Add an uppercase letter.")

if not check_digit(password):
    print("- Add at least one number.")

if not check_symbol(password):
    print("- Add at least one special symbol.")

if score == 5:
    print("- All strength rules satisfied.")
