def goodday(name, ending):
    print("good day," +name)
    print(ending)
    return"ok"
a = goodday("shubham","thankyou")
print(a)

def goodday(name, ending = "thankyou"): #if we assign the value to the ending then it will print thatbvalue only but if we dont then 
                                         #by default it will print the value given in the function definition
    print(f"good day, {name}")
    print(ending)
goodday("shubham")

