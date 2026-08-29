words = "donkey"
with open("file.txt", "r") as f:
    content = f.read()
    contentNew  = content.replace(words ,"######")

with open("file.txt", "w") as f:
     f.write(content)