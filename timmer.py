import time

seconds=int(input("enter the time in seconds: "))
while seconds > 0:
    mins,secs=divmod(seconds,60)
    time_formate=f'{mins:02}:{secs:02}'
    print(f"time left:{time_formate}",end='\r')
    time.sleep(1)
    seconds -=1
    
print("\ntime's up!")