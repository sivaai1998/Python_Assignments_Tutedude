# Read File Safely(Error handling inside the File Handling Only)
import os
# 1. Ask user for a file name to open a file
filename = input("Enter a file name : ")

if os.path.exists(f"{filename}.txt"):
    with open(f"{filename}.txt","r") as file:
        r_file = file.read()
        print(r_file)
else:
    print("File not found.Please check the filename")