'''
Neon Number
A Neon Number is a number in which the sum of the digits of its square is equal to the original number.
'''
n=int(input("enter a number"))
square=n**2
temp=square
digit_sum=0
while temp>0:
    p_s=temp%10
    digit_sum+=p_s
    temp=temp//10

if digit_sum==n:
    print("it is a neon number")
else:
    print("it is not a neon number")
