import time

def timer(seconds):
    while seconds > 0:
        if seconds >= 60:
            minutes = seconds//60
            remainder = seconds%60
        if remainder < 10:
            if minutes < 10:
                print(f"0{minutes}:0{remainder}")
            else:
                print(f"{minutes}:0{remainder}")
        else:
            if minutes < 10:
                print(f"0{minutes}:{remainder}")
            else:
                print(f"{minutes}:{remainder}")
    else:
        if seconds < 10:
            print(f"00:0{seconds}")
        else:
            print(f"00:{seconds}")
    time.sleep(1)
    seconds -= 1
    print("Time's up!")
