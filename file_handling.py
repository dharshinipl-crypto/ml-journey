with open("notepad.txt","w") as f:
    f.write("first line of the text file\n")
    f.write("this is a sample file\n")
f.close()
try:
    with open("notepad.txt","r") as f:
        content=f.read()
        contents=f.readline()
        print(content)
        print(contents)
    f.close()
except FileNotFoundError:
    print("file not found")
finally:
    print("end of code")