def table():
    n = int(input("enter the number:"))
    for i in range(1,11):
        print(f"{n}*{i}={n*i}")

table()

#alternate way to perform is:
def multiple(n):
    for i in range(1,11):
        print(f"{n}*{i}={n*i}")
multiple(6)
