import re
s = input("ENTER THE STRING: ")
digits = re.findall(r"\d",s)
if digits:
    print(f"DIGITS IN THE STRING ARE: {digits}")
else:
    print("THERE ARE NO DIGITS")    