a = int(input("enter the age :"))
#if elif and else ladder

if(a>18):
    print("you are an adult")

elif(a<0):
    print("you are entering an invalid negative value")

elif(a==0):
    print("your age cannot be zero")
    
else:
    print("you are a child")