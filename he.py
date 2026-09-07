'''n=int(input())
f=n//100
s=(n//10)%10
t=n%10
if f==s and f==t:
    print("All same")
elif f==s or f==t or s==t:
    print("Two same")
else:
    print("All different")'''

'''n=int(input())
match n:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Default")'''

m=int(input())
if m >= 35:
  if m >=75:
    print("Distinction")
  else:
    print("Pass")
else:
    print("Fail")
    
    
