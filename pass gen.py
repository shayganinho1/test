import string
import random
import math

lc = string.ascii_lowercase

uc = string.ascii_uppercase

num = string.digits

punc = string.punctuation

char_pool = ""

password_length = 0

is_running = True

print("Welcome To Password Genarator!")


password_length = int(input("How Many Char Do Yoou Want?"))
while is_running:
    if password_length < 6 or password_length > 14 :
        print("Please Enter A Number Between 8 To 14")
        password_length = int(input("How Many Char Do Yoou Want?"))
    else :
        lcyn = (input("Do You Like To Have Lowercase In Pass?(Y/N)"))

        ucyn = (input("Do You Like To Have Uppercase In Pass?(Y/N)"))

        numyn = (input("Do You Like To Have Numbers In Pass?(Y/N)"))

        puncyn = (input("Do You Like To Have Punctuations In Pass?(Y/N)"))


        if lcyn == "Y" and ucyn == "Y" and numyn == "Y" and puncyn == "Y" :
            password = random.choice(lc) + random.choice(uc) + random.choice(num) + random.choice(punc)
            char_pool = char_pool + lc + uc + num + punc
            password_length = password_length - len(password) 
            password_list = random.choices(char_pool, k=password_length)
            password = password + "".join(password_list)
            password = "".join(random.sample(password, len(password)))
            print(f"Here is Your Password:  '{password}'")
            is_running = False
        elif lcyn == "Y" and ucyn == "Y" and numyn == "Y" and puncyn == "N" :
            password = random.choice(lc) + random.choice(uc) + random.choice(num) 
            char_pool = char_pool + lc + uc + num 
            password_length = password_length - len(password) 
            password_list = random.choices(char_pool, k=password_length)
            password = password + "".join(password_list)
            password = "".join(random.sample(password, len(password)))
            print(f"Here is Your Password:  '{password}'")
            is_running = False
        elif lcyn == "Y" and ucyn == "Y" and numyn == "N" and puncyn == "Y" :
            password = random.choice(lc) + random.choice(uc) +  random.choice(punc)
            char_pool = char_pool + lc + uc + punc
            password_length = password_length - len(password) 
            password_list = random.choices(char_pool, k=password_length)
            password = password + "".join(password_list)
            password = "".join(random.sample(password, len(password)))
            print(f"Here is Your Password:  '{password}'")
            is_running = False
        elif lcyn == "Y" and ucyn == "Y" and numyn == "N" and puncyn == "N" :
            password = random.choice(lc) + random.choice(uc) 
            char_pool = char_pool + lc + uc 
            password_length = password_length - len(password) 
            password_list = random.choices(char_pool, k=password_length)
            password = password + "".join(password_list)
            password = "".join(random.sample(password, len(password)))
            print(f"Here is Your Password:  '{password}'")
            is_running = False
        elif lcyn == "Y" and ucyn == "N" and numyn == "Y" and puncyn == "Y" :
            password = random.choice(lc)+ random.choice(num) + random.choice(punc)
            char_pool = char_pool + lc + num + punc
            password_length = password_length - len(password) 
            password_list = random.choices(char_pool, k=password_length)
            password = password + "".join(password_list)
            password = "".join(random.sample(password, len(password)))
            print(f"Here is Your Password:  '{password}'")
            is_running = False
        elif lcyn == "Y" and ucyn == "N" and numyn == "N" and puncyn == "Y" :
            password = random.choice(lc) + random.choice(punc)
            char_pool = char_pool + lc + punc
            password_length = password_length - len(password) 
            password_list = random.choices(char_pool, k=password_length)
            password = password + "".join(password_list)
            password = "".join(random.sample(password, len(password)))
            print(f"Here is Your Password:  '{password}'")
            is_running = False
        elif lcyn == "Y" and ucyn == "N" and numyn == "N" and puncyn == "N" :
            password = random.choice(lc)
            char_pool = char_pool + lc 
            password_length = password_length - len(password) 
            password_list = random.choices(char_pool, k=password_length)
            password = password + "".join(password_list)
            password = "".join(random.sample(password, len(password)))
            print(f"Here is Your Password:  '{password}'")
            is_running = False
        elif lcyn == "N" and ucyn == "Y" and numyn == "Y" and puncyn == "Y" :
            password = random.choice(uc) + random.choice(num) + random.choice(punc)
            char_pool = char_pool + uc + num + punc
            password_length = password_length - len(password) 
            password_list = random.choices(char_pool, k=password_length)
            password = password + "".join(password_list)
            password = "".join(random.sample(password, len(password)))
            print(f"Here is Your Password:  '{password}'")
            is_running = False
        elif lcyn == "N" and ucyn == "N" and numyn == "Y" and puncyn == "Y" :
            password = random.choice(num) + random.choice(punc)
            char_pool = char_pool + num + punc
            password_length = password_length - len(password) 
            password_list = random.choices(char_pool, k=password_length)
            password = password + "".join(password_list)
            password = "".join(random.sample(password, len(password)))
            print(f"Here is Your Password:  '{password}'")
            is_running = False
        elif lcyn == "N" and ucyn == "N" and numyn == "N" and puncyn == "Y" :
            password = random.choice(punc)
            char_pool = char_pool + punc
            password_length = password_length - len(password) 
            password_list = random.choices(char_pool, k=password_length)
            password = password + "".join(password_list)
            password = "".join(random.sample(password, len(password)))
            print(f"Here is Your Password:  '{password}'")
            is_running = False
        else:
            print("You can not have a password with nothing")
