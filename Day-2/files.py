#with automatically closes the file after operations
# open() as file, here file is the alias
with open("prac.txt","r") as file:
    content = file.read()
print(content)

with open("prac.txt","w") as file:
    # if the file doesn't exist, it creates a new file, else if the file exists, the content gets replaced by the new message
    file.write("Hello World, sreyas is an intern")

with open("prac.txt","a") as file:
    # if the file doesn't exist, it creates a new file, else if the file exists, the content gets replaced by the new message
    file.write("\n\nthis was added in the append method")

#r+ indicates read + write, file must exist before hand
with open("prac.txt", "r+") as file:
    content = file.read()
    file.write("\nAdded new text using r+")

#w+ first overwrites the file and then allows reading
with open("prac.txt", "w+") as file:
    file.write("New Content")


# for non text data, we use binary mode
with open("image.png", "rb") as file:
    img = file.read()

with open("copy.png", "wb") as file:
    file.write(img)