f = open("new file.txt")
print(f.read())
f.close()

# the same can be written using with statement like this 
with open("new file.txt") as f:
    print(f.read())

# now we do not have to write the f.close()file to close it