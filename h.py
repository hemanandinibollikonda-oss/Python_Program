'''
Increasing number triangle:

n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()


Repeated number triangle:

n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(i,end=" ")
    print()



Inverted number triangle:

n=5
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()'''


floyds number triangle:

n=int(input())
num=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(num,end=" ")
        num=num+1
    print()

Palindromic number pyramid:
n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for j in range(1,i+1):
        print(j,end=" ")
    for j in range(i-1,0,-1):
        print(j,end=" ")
    print()


Reverse number triangle:


n=5
for i in range(1,n+1):
    for j in range(i,n+1):
        print(j,end=" ")
    print()


















    
