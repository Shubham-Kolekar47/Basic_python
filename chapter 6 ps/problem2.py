a= int(input("enter the marks of subject 1:"))
b= int(input("enter the marks of subject 2:"))
c= int(input("enter the marks of subject 3:"))
if(a>33)&(b>33)&(c>33):
    print("pass")
else:
    print("fail")
percentage = ((a+b+c)/300)*100
print("percentage is",percentage)
