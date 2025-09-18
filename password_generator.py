import random

def generate_password(length=8):
    lowercase='abcdefghijklmnopqrstuvwxyz'
    uppercase='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    digits='0123456789'
    all_characters = lowercase +uppercase+digits
    password=[]
    for _ in range(length):
        password.append(random.choice(all_characters))
    return ''.join(password)
if __name__=="__main__":
    print("simple password generator")
    length = int(input("enter your passord: ") or 8 )
    password=generate_password(length)
    print("\nyour password is:",password)    