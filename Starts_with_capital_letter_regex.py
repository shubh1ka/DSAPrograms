import re
emaill=input()
# test@gmail.com

result = re.sub(r'[^a-zA-Z0-9\W+@+[a-zA-Z0-9]+.\[a-zA-Z0-9]{2}$',"*" ,emaill)
print(result)
# if result:
#     print("Valid password")
# else:
#     print("Invalid password")