import random

user_choice= int(input("enter your choice: type 0 for rock ,type 1 for paper,type 2 for scissor: "))
system_choice=random.randint(0,2)
print("system chose:")
print(system_choice)
if system_choice==user_choice:
    print("draw:")
elif system_choice > user_choice:
    print("you lose")
elif system_choice < user_choice:
    print("you win")
elif system_choice ==0 and user_choice==2:
    print("you lose")
elif system_choice==2 and user_choice==0:
    print("you win")
