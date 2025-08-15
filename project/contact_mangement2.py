# using function and basic cooncept using 

contacts={}

while True:
    print("\ncontact book app")
    print("2. create contact")
    print("2. view contact")
    print("3. update contact")
    print("4. delet contact")
    print("5. search contact")
    print("6. count contact")
    print("7. exit")
    choice = input("enter your choice")
# in this module we add contact inforamtion 
    if choice=="1":
        name = input("ente your name")
        if name in contacts:
            print("already exist")
        else:
            age=input("enter user age")
            email=input("enter user email")
            mobile_number=input("emter user mobile number:")
        contacts[name]={"age":int(age) ,'email' :email,'mobile number':mobile_number}

    elif choice=="2":
       name=input("enter the name you want to search")
       if name in contacts:
        #    contact=contacts[name]
           print(f"name:{name},age:{age},mobile number {mobile_number}")
       else:
           print("conatct not found")


    elif choice=="3" :
        name=input("enter the contact you want to update")      
        if name in contacts:
            age=input("enter user age")
            email=input("enter user email")
            mobile_number=input("emter user mobile number:")
            contacts[name]={"email":{email},'age':{age},"mobile number": {mobile_number}}
        else:
            print("contact is not found")
            

    elif choice=="4":
        name=input("enter the name you wnat to delet ")
        if name in contacts:
            del contacts[name]
            print("deleted succefully")

    elif choice=="5":    
        search_name=input("eneter the  search name:")
        found = False
        for name , details in contacts.items():
            if search_name.lower() in name.lower():
                print(f"found - name {name} , Age :{age} , Mobile number:{mobile_number}")
                found=True

            if not found:
                print("number you have entered is not found")        

    elif  choice=="6":
        print(f"total number of the contact in your list is {len(contacts)}")

    elif choice=="7":
        print("good bye ..... closing the contact book app") 
        break
    else:
        print("invalid input ")
    
        


