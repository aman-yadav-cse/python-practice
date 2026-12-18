name=input("Enter your name: ")
skill1=input("Enter the 1st skill you want to learn: ")
skill2=input("Enter the 2nd skill you want to learn: ")
skill3=input("Enter the 3rd skill you want to learn: ")
with open("notes.txt","w",encoding="utf-8") as file:
    file.write(f"{name}\n")
    file.write(f"{skill1}\n")
    file.write(f"{skill2}\n")
    file.write(f"{skill3}\n")
with open("notes.txt","r",encoding="utf-8") as file:
    contents=file.read()
print(contents)
