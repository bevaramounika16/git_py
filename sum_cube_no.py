n=int(input("enter a number"))
sum=0
cube=1
for i in range(1,n+1):
    sum+=i
    cube=i**3
print("sum of n numbers", sum)
print("cube of n numbers",cube)