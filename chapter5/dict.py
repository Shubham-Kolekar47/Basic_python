marks = {
    "shubham" : 42,
    "ricky" : 67,
    "haster" : 78
}

print(marks, type(marks))
print(marks["shubham"])

print(marks.items()) # it means all the item on left handside written particularly with its righthand side
print(marks.keys()) #means the values on the left side of the given example
print(marks.values()) # it means the values on the right hand side
marks.update({"shubham": 99 , "ramp": 98})
print(marks)

print(marks.get("harry"))
print(marks.get("shubham"))
print(marks["shubham"])   # prints none
print(marks.get("shubham")) #returns an error
marks.clear()
print(marks)