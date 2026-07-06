import demoji

text = input("Enter your text: ")

print('''
1: Detect emojis in a String
2: Remove the emoji
3: replace the emoji into descriptive text
''')

choices = int(input("Enter you choice: "))

match choices:
    case 1: print(demoji.findall(text)) # to detect emojis 
    case 2: print(demoji.replace(text, "")) # to remove emojis 
    case 3: print(demoji.replace_with_desc(text)) # to replace emojis with description 
    case _: print("Invalid Input")