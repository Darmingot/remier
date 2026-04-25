import os
import sys
from pathlib import Path

# WARNING
print ("!!!WARNING!!! THIS PROGRAM WILL RENAME ALL THE FILES IN THE SAME FOLDER AS THIS PROGRAM!!!")
print ("!!!IF YOU ARE WORRIED OF THIS GOING WRONG, PLEASE BACKUP YOUR FILES!!!")
print ("v0.1.0 - 2026-04-25")

# COUNTER FOR FILES
count = 0

# NAME SECTION
new_name = input("Please enter name in what you want your files: ")

# FORMAT SECTION
print ("1. [number]_file_name_here.extension")
print ("2. file_name_here_[number].extension")
format = input("Please enter format for your files: ")

# GETTING PATH
path = Path(sys.argv[0]).parent
file = Path(sys.argv[0]).name

# LOOP THOUGHT ALL FILES IN DIR
for e in os.scandir(path):
    # CHECK IF IT'S A FILE!
    
    if e.is_file():

        if e.name == file :
            continue

        # CHECKING EXTENSION
        extension = e.name.split(".")

        # FORMAT SECTION
        if format == "1":
            os.rename(f"{path}\\{e.name}", f"{path}\\{count}_{new_name}.{extension[1]}")
        elif format == "2":
            os.rename(f"{path}\\{e.name}", f"{path}\\{new_name}_{count}.{extension[1]}")
        count = count + 1

