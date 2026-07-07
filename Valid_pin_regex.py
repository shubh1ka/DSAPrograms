import re
pin=(input())
pattern = r'^\d{6,}$'
result= re.fullmatch(pattern,pin)
if result:
    print("Valid Print")
else:
    print("Invalid Print")