'''
1. What is a Harshad Number?
A Harshad Number is a number that is exactly divisible by the sum of its digits.
'''
num=int(input("enter a number"))
n=num
sum=0
while n>0:
    s=n%10
    sum+=s
    n=n//10

if n%sum==0:
    print("Harshad number")
else:
    print("Not a Harshad number")
