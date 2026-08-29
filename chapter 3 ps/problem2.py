name = input("enter your name:")
date = input("enter the date :")
print(f"Dear {name}\nyou are selected\n{date}")


letter = '''Dear <|name|>
you are selected
<|date|>'''
print(letter.replace("<|name|>","shubham").replace("<|date|>","20 jan 2026"))