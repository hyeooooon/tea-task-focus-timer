import tkinter as tk

class Timer:
    def __init__(self, name, time_seconds, window, display):
        self.name = name
        self.time = time_seconds
        self.time_left = time_seconds
        self.running = False
        self.window = window
        self.display = display
        self.set_display()

    def start(self):
        self.running = True
        self.tick()

    def pause(self):
        self.running = False

    def reset(self):
        self.time_left = self.time
        self.set_display()
    
    def tick(self):
        if self.running:
            if self.time_left <= 0:
                self.pause()
                # blink UI 
                # play beep sound when finished
            else:
                self.time_left -= 1
                self.set_display()
                self.window.after(1000, self.tick)
    
    def set_display(self):
        self.display.set(str(self.time_left//60).zfill(2) + ":" + str(self.time_left%60).zfill(2))

class PomodoroTimer:
    def __init__(self, name, time_focus, time_rest, window, display)
        self.name = name
    


# -- Basic UI Prototype --

'''
window = tk.Tk()
display = tk.StringVar()
timer = Timer("25 Minutes", 25 * 60, window, display)
label = tk.Label(timer.window, textvariable = timer.display)
start_button = tk.Button(timer.window, text = "Start", command = timer.start)
pause_button = tk.Button(timer.window, text = "Pause", command = timer.pause)
reset_button = tk.Button(timer.window, text = "Reset", command = timer.reset)

label.pack()
start_button.pack()
pause_button.pack()
reset_button.pack()

timer.window.mainloop()
'''