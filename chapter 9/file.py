'''
a = this is a long string which tells us about emails
'''

f = open("new file.txt","r") #"r" means read mode and "w" means write mode
data = f.read()
print(data)
f.close()