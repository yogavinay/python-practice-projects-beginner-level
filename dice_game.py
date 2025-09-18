import random

while True:
    choice= input(' want to play? (y/n): ').lower()
    if choice== 'y':
      die1= random.randint(1,6)
      die2= random.randint(1,6)
      print(f"({die1},{die2})")
    elif choice== 'n':
      break
    print("thanks  playing")
else:
   print("invalid choice")

   