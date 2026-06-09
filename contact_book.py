contacts = {}

while True:
    print("\n Contact Book App")
    print('1.Create Contact')
    print('2.View Contact')
    print('3.Update Contact')
    print('4.Delete Contact')
    print('5.Search Contact')
    print('6.Count Contact')
    print('7.Exit Contact')

    choice = input("Enter your choice:")
    if choice == '1':
        name = input('Enter the name ')
        if name in contacts:
            print(f'the name{name} is already exists in contacts')
        else:
            age =input('Enter the age:')
            email =input('Enter the email:') 
            mobile = input('Enter the mobile:')
            contacts[name]={'age':int(age),'email':email,'mobile':mobile}
            print(f'Contact name {name} has been added!')


    elif choice == '2':
        name = input("Enter the name ")
        if name in contacts:
            contact = contacts[name]
        
            print(f'Name:{name}, Age:{contact["age"]}, Mobile number:{contact["mobile"]}')
        else:
            print('Contact not found!')

    elif choice =="3":
        name = input("Enter the name ")
        if name in contacts:
            age = input("enter the age to update")
            email = input("enter the email to update")
            mobile=input("enter the mobile to update")
            contacts[name]={'age':int(age),'email':(email),'mobile':(mobile)}
            contacts[name] = {'age': int(age), 'email': email, 'mobile': mobile}

        else:
            print("Contact is not found!")

    elif choice == '4':
        name = input("enter the name to delete")
        if name in contacts:
            del contacts[name]
            print(f'the contact name {name } has been deleted!')
        else:
            print('The name was not found')


    elif choice == '5':
        search_name = input("enter the name you want to search")
        found = False
        for name,contact in contacts.items():
            if search_name.lower() in name.lower():
                print("Contact name is found!")
                found = True
        if not found :
            print("no contact in not found!")

    elif choice =="6":
        print(f'The contact book contains of number{len(contacts)}')

    elif choice =='7':
        print("exit the program..Take care")
        break
    else:
        print("choose between 1 to 7")
