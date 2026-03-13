'''contacts ={'8600236140':'Priyanka','8600728009':'Surabhi','9561187284':'Shripad'}
while True:
    ch=int(input("\nEnter a Choice :\n1.Add a Contact \n2.Update a Contact \n3.Delete a Contact\n4.Show all Contacts \n5.Exit:"  ))
    print()
    if ch==1:
        print("------> Add a Contact ")
        mono=input("Enter MoNo to Add:")
        name=input("Enter Name to Add:")
        contacts[mono]=name
        print("------> CONTACT ADDED !")
    elif ch==2:
        print("------> Update a Contact ")
        mono = input ("Enter MoNo to Update:")
        name = input ("Enter Name to Update:")
        contacts.update({mono:name})
        print("------> CONTACT UPDATED !")
    elif ch==3:
        print("------> Delete a Contact")
        mono = input("Enter MoNo to Delete")
        contact.pop(mono)
        print("------> CONTACT DELETED")
    elif ch==4:
        print("------> Show all Contact")
        srno = 1
        print("SR  MONO  NAME")
        for mono,name in contacts.items():
            print(srno,')',mono,  name)
            srno = srno+1
    elif ch==5:
        print("------> Exit")
        break
    else:
        print("------> INVALID CHOICE")
        '''


contacts = {
    '8600236140': 'Priyanka',
    '8600728009': 'Surabhi',
    '9561187284': 'Shripad'
}

emergency_contacts = set()

while True:
    ch = int(input(
        "\nEnter a Choice:\n"
        "1. Add Contact\n"
        "2. Update Contact\n"
        "3. Delete Contact\n"
        "4. Show All Contacts\n"
        "5. Search Contact\n"
        "6. Add Emergency Contact\n"
        "7. Remove Emergency Contact\n"
        "8. Show Emergency Contacts\n"
        "9. Exit\n"
    ))
    print()

    # 1. ADD CONTACT
    if ch == 1:
        mono = input("Enter Mobile No to Add: ")
        if mono in contacts:
            print("Contact already exists!")
        else:
            name = input("Enter Name: ")
            contacts[mono] = name
            print("Contact Added Successfully")

    # 2. UPDATE CONTACT
    elif ch == 2:
        mono = input("Enter Mobile No to Update: ")
        if mono in contacts:
            name = input("Enter New Name: ")
            contacts[mono] = name
            print("Contact Updated Successfully")
        else:
            print("Contact not found")

    # 3. DELETE CONTACT
    elif ch == 3:
        mono = input("Enter Mobile No to Delete: ")
        if mono in contacts:
            contacts.pop(mono)
            emergency_contacts.discard(mono)  # also remove from emergency
            print("Contact Deleted Successfully")
        else:
            print("Contact not found")

    # 4. SHOW ALL CONTACTS
    elif ch == 4:
            print("SR  MOBILE NO     NAME")
            sr = 1
            for mono, name in contacts.items():
                print(sr, mono, name)
                sr += 1

    # 5. SEARCH CONTACT
    elif ch == 5:
        mono = input("Enter Mobile No to Search: ")
        if mono in contacts:
            print("Name:", contacts[mono])
        else:
            print("Contact not found")

    # 6. ADD EMERGENCY CONTACT
    elif ch == 6:
        mono = input("Enter Mobile No to mark as Emergency: ")
        if mono in contacts:
            emergency_contacts.add(mono)
            print("Emergency Contact Added")
        else:
            print("Contact not found")

    # 7. REMOVE EMERGENCY CONTACT
    elif ch == 7:
        mono = input("Enter Mobile No to remove from Emergency: ")
        if mono in emergency_contacts:
            emergency_contacts.remove(mono)
            print("Emergency Contact Removed")
        else:
            print("Not an Emergency Contact")

    # 8. SHOW EMERGENCY CONTACTS
    elif ch == 8:
        if not emergency_contacts:
            print("No Emergency Contacts")
        else:
            print("Emergency Contacts:")
            for mono in emergency_contacts:
                print(mono, contacts[mono])

    # 9. EXIT
    elif ch == 9:
        print("Thank you! Exiting Contact Application")
        break

    else:
        print("Invalid Choice")

