import re

password=input()
pattern = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])[a-zA-Z0-9!@#$%&_+-]{8,}]$'
result = re.fullmatch(pattern,password)
if result:
    print("Valid password")
else:
    print("Invalid password")