#Python Read Files (.txt, .json, .csv)

import json
import csv


file_path = ("test.txt")

# READ TXT FILES
'''
try:
    with open(file_path, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("Permission Error. You do not have access to read file.")
'''


# READ JSON FILES
'''
try:
    with open(file_path, "r") as file:
        content = json.load(file)
        print(content)
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("Permission Error. You do not have access to read file.")
'''


# READ CSV FILES
try:
    with open(file_path, "r") as file:
        content = csv.reader(file)
        for line in content:
            print(line)
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("Permission Error. You do not have access to read file.")

