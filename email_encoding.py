emaill = input()
username, domain = emaill.split('@')
if len(emaill)<=2:
    masked = username
else:
    masked = username[0]+"*"*(len(emaill)-2)+domain[-1]
print(masked)
