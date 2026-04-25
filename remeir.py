from datetime import datetime
import os
import sys
from pathlib import Path


# WARNING
print ("!!!WARNING!!! PLASE READ - THIS PROGRAM WILL RENAME ALL THE FILES IN THE SAME FOLDER AS THIS PROGRAM!!!")
print ("!!!IF YOU ARE WORRIED OF THIS GOING WRONG, PLEASE BACKUP YOUR FILES!!!")
print ("v0.2.0 - 2026-04-25")

# COUNTER FOR FILES
count = 0

# NAME SECTION
new_name = input("Please enter name in what you want your files: ")

# FORMAT SECTION
print ("1. [number_]file_name_here.extension")
print ("2. file_name_here[_number].extension")
print ("3. [date_]file_name_here.extension")
print ("4. file_name_here[_date].extension")
format = int(input("Please enter format for your files: "))

# GETTING PATH
path = Path(sys.argv[0]).parent
file = Path(sys.argv[0]).name

# LOOP THOUGHT ALL FILES IN DIR
for e in os.scandir(path):
    # CHECK IF IT'S A FILE!
    
    if e.is_file():

        if e.name == file :
            continue
        
        # GET DATE OF THE SELECTED FILE
        created = os.path.getctime(file)
        dr = datetime.fromtimestamp(created)
        date = f"{dr.year}_{dr.month}_{dr.day}"

        # CHECKING EXTENSION
        extension = e.name.split(".")

        # FORMAT SECTION
        match format:
            case 1:
                os.rename(f"{path}\\{e.name}", f"{path}\\{count}_{new_name}.{extension[1]}")
            case 2:
                os.rename(f"{path}\\{e.name}", f"{path}\\{new_name}_{count}.{extension[1]}")
            case 3:
                os.rename(f"{path}\\{e.name}", f"{path}\\{date}_{count}_{new_name}.{extension[1]}")
            case 4:
                os.rename(f"{path}\\{e.name}", f"{path}\\{new_name}_{date}_{count}.{extension[1]}")
        count = count + 1