#contact book application

contact = {}
#add contact
def addcontact():
    num = int(input("enter the mobile number :"))
    if num in contact:
        print("number already exixts.")
    else:
       name = input("Enter name: ")
       contact[name] = num
       print("Contact added successfully.")

#search contact
def searchcontact():
    number = int(input("enter the number:"))
    for name,num in contact.items():
        if num == number :
            print("contact found")
            print("name" , name)
            print("number" , contact[name])
            return
    else :
        print("contact not found")

    
#update number
def updatenumber():
    oldnumber = int(input("enter old number:"))
    newnumber = int(input("enter new number:"))
    for name , num in contact.items(): 
        if num == oldnumber:
            contact[name]=newnumber
            print("number updated successfully")
            return
    else :
        print("contact number not found")


#delete contact
def deletecontact():
    number = int(input("enter the number: "))
    for name , num in contact.items():
        if num  == number:
            del contact[name]
            print("contact number deleted succesfully")
            return
    else:
        print("number not found")


#display all contacts
def displaycontact():
    if  not contact:
        print("record not found")
    else:
        print("all conatcts")
        for name ,number in contact.items():
            print(f"number:{number}")
            print(f"name:{name}")
    
#main menu
print("\n=====CONTACT BOOK APP=====")
print("1. Add CONTACT")
print("2. SEARCH CONTACT")
print("3. UPDATE NUMBER")
print("4. DELETE CONTACT")
print("5. DISPLAY ALL CONTACT")
print("6. EXIT")

while True:

    choice = int(input("enter your choice:"))

    if choice == 1:
        addcontact()

    elif choice == 2:
        searchcontact()

    elif choice == 3:
        updatenumber()

    elif choice == 4:
        deletecontact()

    elif choice == 5:
        displaycontact()

    elif choice == 6:
        print("THANK YOU")
        break

    else:
        print("Invalid Choice")