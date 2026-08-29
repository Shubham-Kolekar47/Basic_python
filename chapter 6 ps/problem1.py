a= int(input("enter the first number:"))
b= int(input("enter the second number:"))
c= int(input("enter the third number:"))
d= int(input("enter the fourth number:"))
if(a>b and a>c and a>d):
    print("a is the greatest",a)
elif(b>a and b>c and b>d):
    print("b is the greatest",b)
elif(c>a and c>b and c>d):
    print("c is the greatest",c)
elif(d>a and d>b and d>c):
    print("d is the greatest",d)