while True:
    password = input("Enter a password to be checked: ")

    length = len(password)
    number = any(char.isdigit() for char in password)
    upper = any(char.isupper() for char in password)

    if length < 6: print("Password strength: Weak")
    elif 6 <= length <= 10 and number:
        print("Password strenght: Medium")
        
    elif length > 10 and number and upper:
        print("Password strength: Strong")
    else:
        print("Password")
    
    again = input("Do you want to check another password?(Y/N):")    
    if again != "Y":
        break
    
print("See you Next time!")