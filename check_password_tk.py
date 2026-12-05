import re
from tkinter import tk

def check_password_strength(psw):
    pass_len = 0
    fed = []

    if len(psw) >=8:
        pass_len += 1
    else:
        return re.fed("Yoour password should be 8 character: ")

    if re.search(r"[A-Z]", psw):
        