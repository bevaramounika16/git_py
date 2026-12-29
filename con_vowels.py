s=input("enter a string ")
v=0
c=0
vowels={"a","e","i","o","u"}
for i in s:
    if i.isalpha():
            if i.lower() in vowels:

                    v+=1
            else:
                    c+=1
print("vowels:",v)
print("consonents:", c)