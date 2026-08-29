f = open("new file.txt")
# data = f.read()
# print(data , type(data))

data1 = f.readline()
print(data1 , type(data1))

data2 = f.readline()
print(data2 , type(data2))

data3 = f.readline()
print(data3 , type(data3))

data4 = f.readline()
print(data4 , type(data4))  #if we write more readlines and there are no line there then it will print nothing


data= f.readline()
while(data!=""):
    print(data)
    data= f.readline()
f.close()