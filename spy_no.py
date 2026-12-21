'''
Spy Number
A Spy Number is a number in which the sum of its digits is equal to the product of its digits.

'''
num=int(input("enter a number"))
n=num
num_sum=0
num_pro=0

while n<0:
    n=n%10
    num_sum+=n
    num_pro+=n
    n=n//10
if num_sum==num_pro:
    print("it is a spy number")
else:
    print("it is not a spy  number")