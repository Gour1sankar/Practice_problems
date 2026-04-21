import re
email = input("ENTER THE EMAIL: ")
pattern =  r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+$'
if re.findall(pattern,email):
    print(f"{email} is valid")
else:
    print(f"{email} is not valid")    