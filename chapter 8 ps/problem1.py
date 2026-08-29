def greatest():
    a = int(input("enter the number:"))
    b = int(input("enter the number:"))
    c = int(input("enter the number:"))
    if(a>b)&(a>c):
        print(f"a is the greatest {a}")
    elif(b>a)&(b>c):
        print(f"a is the greatest {b}")
    elif(c>a)&(c>b):
        print(f"a is the greatest {c}")

greatest()