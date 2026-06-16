filename = input("Enter File Name : ")

try:
    f = open(filename, "r")
    content = f.read()
    try: 
        if content != "":
            print(content)
        else:
            raise ValueError
    except ValueError:
        print("File Is Empty")
except FileNotFoundError:
    print("File Does Not Exist")