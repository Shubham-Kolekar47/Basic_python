a= int(input("enter the first number:"))
b= int(input("enter the second number:"))
c= int(input("enter the third number:"))
d= int(input("enter the fourth number:"))
if(a>b) & (a>c) & (a>d):
    print("a is the greatest")
elif(b>a) & (b>c) & (b>d):
    print("b is the greatest")
elif(c>a) & (c>b) & (c>d):
    print("c is the greatest")
elif(d>a) & (d>b) & (d>c):
    print("d is the greatest")