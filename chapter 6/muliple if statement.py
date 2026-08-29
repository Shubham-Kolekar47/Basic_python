n= int(input("enter the age :"))
#if elif and else ladder

#start of first if statment
if(n%2 == 0):
    print("age is even")
# end of if statement 1

# start of if statement 2
if(n>18):
    print("you are an adult")

elif(n<0):
    print("you are entering an invalid negative value")

elif(n==0):
    print("your age cannot be zero")
    
else:
    print("you are a child")
# end of if statement 2