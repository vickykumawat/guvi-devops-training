
#r, w, a, x

# file=open("sample.txt","w")

# file.write("This is a sample text file.\n")
# file.write("It contains guvi teaching sample text.\n")  
# file.close()

# file=open("sample.txt","r")
# content=file.read()

# print(content)

# file.close()

# file=open("sample.txt","a")

# file.write("This new line of my sample file.\n")
# file.close()

with open("sample.txt", "r") as file:
    content = file.read()
    print(content)