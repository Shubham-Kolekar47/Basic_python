str = "hey shubham you are very bad "

f = open("myfile.txt","a") #if we write "" there instead of "w" or"r" then it will append the string given and print it
                                      #again in the back of the same string
f.write(str)
f.close()