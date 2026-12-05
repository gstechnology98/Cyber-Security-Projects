import re

def check_password_strength(psw):
    lenth = 0

    fed = []

    #check password length
    if len(psw)>=8:
        lenth += 1
    else:
        fed.append("Your password should be 8 character length")
    
    #check uppercase letter
    if re.search(r"[A-Z]",psw):
        lenth += 1
    else:
        fed.append("Uppercase letter missing")
    
    #Check lowercase
    if re.search(r"[a-z]",psw):
        lenth += 1
    else:
        fed.append("Lowercase letter missing")

    #Check digits
    
    if re.search(r"\d",psw):
        lenth += 1
    else:
        fed.append("Digit missing")

    #Check Specific character
    if re.search(r"[!@#$%&*(){}?,]",psw):
        lenth += 1
    else:
        fed.append("Your password should be at least !@#$%&*(){}?,")


    #check length
    if lenth == 5:
        return "Strong Password!!"
    else:
        return "Weak Password." + " ".join(fed)

password = input("Enter Your Password: ")
print(check_password_strength(password))