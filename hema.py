
n=int(input())
temp=n
sum=0
d=n%10
for i in range(n):
    fact=1
sum=sum+fact
if sum==fact:
    print("Strong number")
else:
    print("Not a strong number")















'''
Palindrome between two numbers:
    
s=int(input())
e=int(input())
for i in range(s,e+1):
    n=i
    rev=0
    while i!=0:
        d=i%10
        rev=rev*10+d
        i=i//10
    if n==rev:
        print(n,end="")



Armstrong or not
        

n=int(input())
temp=n
p=len(str(n))
s=0
while n!=0:
    d=n%10
    s=s+d**p
    n=n//10
if s==temp:
    print("Armstrong stronger")
else:
    print("Not an armstrong")'''




