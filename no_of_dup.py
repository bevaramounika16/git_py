s=input("enter a string:")
lis=[]
count=[]
for i in s:
    count=0
    for j in s:
        if i==j:
            count+=1
    if count>1:
        if i not in lis:
            lis.append(i)
print("dublicates are ",lis)