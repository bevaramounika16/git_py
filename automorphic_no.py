n=int(input("enter a number"))
temp=n
square=n*n
while temp>0:
    n_p=square%10
    n_s=temp%10
    if n_p!=n_s:
        break
    square=square//10
    temp=temp//10
if temp==0:
    print("automorphic number")
else:
    print("it is not automorphic")
