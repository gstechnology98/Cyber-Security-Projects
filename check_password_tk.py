import re
import tkinter as tk

def check_password_strength(psw):
    pass_len = 0
    fed = []

    if len(psw) >=8:
        pass_len += 1
    else:
        fed.append("* Yoour password should be 8 character: ")

    if re.search(r"[A-Z]", psw):
        pass_len += 1
    else:
        fed.append("* Uppercase Letter Missing.")

    if re.search(r"[a-z]", psw):
        pass_len += 1
    else:
        fed.append("Your password should be at least 8 characters.")


    if re.search(r"\d",psw):
        pass_len += 1
    else:
        fed.append("Degit Missing.")

    if re.search(r"[!@#$%^&*()<>?}|]",psw):
        pass_len += 1
    else:
        fed.append("Special Character missing.")

    fedback_text = "\n".join(fed)


    if pass_len <=4:
        return f"Weak password! \n{fedback_text}", "Red"
    elif pass_len >=4 & pass_len<8:
        return f"Midean Password! \n{fedback_text}" + "Yellow"
    else:
        return "Strong Password!" + "Green"
def evaluate():
    psw = entry.get()
    message, color = check_password_strength(psw)
    result_label.config(text = message, fg = color)

def clear_btn():
    entry.delete(0, tk.END)
    result_label.config(text ="")

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("300x260")
root.padx = 50

tk.Label(root, text = "Enter your password", font = ("Arial", 14)).pack(pady = (15,5))

entry = tk.Entry(root, show="#", font = ("Arial", 12), width = 30)
entry.pack(pady = 12)

check_btn = tk.Button(root, text = "Check Password Strength", command = evaluate, font=("Arial, 14"))
check_btn.pack(pady = 15)

result_label = tk.Label(root, text="", font = ("Arial", 15))
result_label.pack(pady = 15)

clear_buttonn = tk.Button(root, text = "clear",command=clear_btn, font = ("Arial", 15))
clear_buttonn.pack(pady = 12)

root.mainloop()
        