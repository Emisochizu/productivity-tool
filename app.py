import json
import tkinter as tk
from fractions import Fraction
with open("data.json", "r") as file:
    data = json.load(file)


window = tk.Tk()
window.withdraw()
window.title("Timer")
window.attributes("-topmost", True)
window.geometry("150x70")
pause_button = tk.Button(window, text="Ⅱ",command=lambda: pause_timer())
timer_label = tk.Label(window, text="00:01:00")
timer_label.pack(expand=True)
pause_button.pack(pady=(0,10))
minimum_time = 3600
paused_time = 0
testing = False
work_time = 0
maximum = data["maximum"]
def format_time(seconds):
    if seconds > 3600:
        if seconds//3600 == 1:
            return "1 hour and " + str((seconds%3600)//60) + " minutes. "
        elif seconds > 3600:
            return str(seconds//3600) + " hours and " + str((seconds%3600)//60) + " minutes. "
    elif seconds == 3600:
        return "1 hour. "
    elif seconds > 60:
        return str(seconds//60) + " minutes. "
    elif seconds == 60:
        return "1 minute. "
    else:
        return str(seconds) + " seconds. "
maximum1 = format_time(maximum)
work_text = ""
def pause_timer():
    global paused_time,after_id
    window.after_cancel(after_id)
    paused_time = int(timer_label.cget("text").split(":")[0])*3600 + int(timer_label.cget("text").split(":")[1])*60 + int(timer_label.cget("text").split(":")[2])
    pause_button.config(text="▶", command=resume_timer)
def resume_timer():
    global paused_time,total_seconds
    update_timer(paused_time,"work",total_seconds)
    pause_button.config(text="Ⅱ", command=pause_timer)
def show_setup():
    global total_seconds,hour_entry,minute_entry,setup
    setup = tk.Toplevel(window)
    setup.geometry("300x250+550+300")
    setup.title("Time Customization")
    setup.attributes("-topmost", True)
    hour_entry = tk.Entry(setup)
    hour_label = tk.Label(setup, text="Hours:")
    hour_label.pack(pady=15)
    hour_entry.pack(pady=10)
    minute_entry = tk.Entry(setup)
    minute_label = tk.Label(setup, text="Minutes:")
    minute_label.pack(pady=10)
    minute_entry.pack(pady=10)
def create_start_button():
    global start_button
    start_button = tk.Button(setup, text="Start working", command=time_customization)
    start_button.pack()
def time_customization():
    global minimum_time, start_button,total_seconds,work_time,testing
    hour = Fraction(hour_entry.get())
    minute = Fraction(minute_entry.get())
    total_seconds = round(hour*3600 + minute*60)
    if total_seconds < minimum_time:
        if total_seconds == 10:
            testing = True
            window.deiconify()
            update_timer(total_seconds,"work",total_seconds)
            setup.destroy()
            return
        if work_time == 0:
            start_button.config(text="Please enter a time of at least 1 hour.")
            setup.after(2500, lambda: start_button.config(text="Start working"))
        else:
            window.deiconify()
            update_timer(total_seconds,"work",total_seconds)
            setup.destroy()
    else:
        window.deiconify()
        update_timer(total_seconds,"work",total_seconds)
        setup.destroy()
show_setup()
create_start_button()
def show_notification(notification_type,duration):
    global work_time,maximum,work_text,maximum1,testing
    def continue_working():
        timer_label.config(text="00:00:00")
        notification.destroy()
        show_setup()
        create_start_button()
    def take_break():
        global work_time
        work_time = 0
        timer_label.config(text="00:15:00")
        notification.destroy()
        update_timer(900,"break",900)
    notification = tk.Toplevel(window)
    notification.attributes("-topmost", True)
    notification.title("Notification")
    notification.geometry("900x200+300+300")
    if notification_type =="work":
        work_time += duration
        if work_time > maximum:
            maximum = work_time
            if testing == False:
                data["maximum"] = maximum
                with open("data.json", "w") as file:
                    json.dump(data, file)
            maximum = work_time
            maximum1 = format_time(maximum)
        work_text = format_time(work_time)
        accomplished = tk.Label(
            notification, 
            text="Congratulations! You reached your goal and worked for " + work_text + " Your longest working duration is " + maximum1 + " Do you want to take a break or continue working?",
            wraplength=800
        )
        accomplished.pack(expand=True)
        button_frame = tk.Frame(notification)
        button_frame.pack(expand = True,pady=(0,30))
        continue_button = tk.Button(button_frame, text="Continue working",command=continue_working)
        continue_button.pack(side = "left")
        break_button = tk.Button(button_frame, text="Take a break",command=take_break)
        break_button.pack(side = "left")
    elif notification_type =="break":
        work_time = 0
        stop = tk.Label(notification, text="Your break is over! Let's get back to work!")
        testing = False
        stop.pack(expand = True)
        def close_notification():
            notification.destroy()
            show_setup()
            create_start_button()
        close_button = tk.Button(notification, text="Close", command=close_notification)
        close_button.pack(expand = True)
def update_timer(seconds,notification_type,duration):
    global after_id,pause_button
    if notification_type == "break":
        pause_button.pack_forget()
    else:
        pause_button.config(bg="white")
        pause_button.pack(pady=(0,10))
    hours = seconds//3600
    minutes = (seconds%3600)//60
    remainder = seconds%60
    timer_label.config(text=f"{hours:02d}:{minutes:02d}:{remainder:02d}")
    if seconds == 0:
        show_notification(notification_type,duration)
    seconds -=1
    if seconds >= 0:
        after_id = window.after(1000, update_timer, seconds, notification_type, duration)
window.mainloop()