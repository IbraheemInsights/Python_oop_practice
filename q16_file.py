try:
    f = open("test.txt", "w")
    f.write("Hello, this is a test file!")
    print("File written successfully")
except FileNotFoundError:
    print("Error: File not found!")
finally:
    f.close()
    print("File closed successfully")