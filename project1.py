import string

password = input("Enter your password: ")

length = len(password)

has_upper = any(c.isupper() for c in password)
has_lower = any(c.islower() for c in password)
has_digit = any(c.isdigit() for c in password)
has_symbol = any(c in string.punctuation for c in password)

score = 0

if length >= 8:
    score += 1
if has_upper:
    score += 1
if has_lower:
    score += 1
if has_digit:
    score += 1
if has_symbol:
    score += 1

print("\nPassword Analysis")
print("------------------")
print("Length:", length)
print("Uppercase:", has_upper)
print("Lowercase:", has_lower)
print("Numbers:", has_digit)
print("Symbols:", has_symbol)

if score <= 2:
    print("\nPassword Strength: Weak")
elif score == 3 or score == 4:
    print("\nPassword Strength: Medium")
else:
    print("\nPassword Strength: Strong")