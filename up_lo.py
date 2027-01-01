s=input("enter s string")
count=0
counts=0
for i in s:
    if i.isalpha():
        if i.isupper():
            count+=1
        else:
            counts+=1
    else:
        print("it is not a alphabet")
        break
print("Uppercase letters: ",count)
print("Lowercase letters: ",counts)