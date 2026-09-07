'''k=11
r=not k
print(r)'''

'''s=20>30
r=not s
print(r)'''

'''k=11<22
res=not k
print(res)
print(k)'''

'''s="python"
r="y" in s
print(r)
a="y" not in s
print(a)
b="N" not in s
print(b)'''

'''s=20
r=20
print(id(s))
print(id(r))
b=s is r
print(b)
c=s is not r
print(c)'''

dys=int(input())
yrs=dys//365
rmdys=dys%365
mnths=rmdys//30
rdys=rmdys%30
print(yrs,mnths,rdys)
