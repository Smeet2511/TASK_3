password = input("Enter Password: ")

if len(password) < 8:
    print("Weak Password")

elif (any(c.isupper() for c in password)
      and any(c.islower() for c in password)
      and any(c.isdigit() for c in password)
      and any(not c.isalnum() for c in password)):

    print("Strong Password")

else:
    print("Medium Password")