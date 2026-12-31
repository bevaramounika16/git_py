s=input("enter a string: ")
flag=True
for i in s:
    if not s.isdigit():
        flag=False
        break
if flag:
    print("only digits")
else:
    print("Not only digits")