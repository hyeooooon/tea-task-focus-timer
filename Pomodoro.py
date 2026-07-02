import tkinter as tk

class Timer:
    def __init__(self, name, time_seconds, window, display, on_finish=None):
        self.name = name
        self.time = time_seconds
        self.time_left = time_seconds
        self.running = False
        self.window = window
        self.display = display
        self.set_display()
        self.on_finish = on_finish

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
            if self.isFinished():
                self.pause()
                if self.on_finish:
                    self.on_finish()
                # blink UI 
                # play beep sound when finished
            else:
                self.time_left -= 1
                self.set_display()
                self.window.after(1000, self.tick)
    
    def isFinished(self):
        return self.time_left <= 0
    
    def set_display(self):
        self.display.set(str(self.time_left//60).zfill(2) + ":" + str(self.time_left%60).zfill(2))

class PomodoroTimer:
    def __init__(self, name, time_focus, time_rest, window):
        self.name = name
        self.window = window
        self.focus_display = tk.StringVar()
        self.rest_display = tk.StringVar()
        self.rest_timer = Timer("Rest", time_rest, self.window, self.rest_display, on_finish = self.reset)
        self.focus_timer = Timer("Focus", time_focus, self.window, self.focus_display, on_finish = self.rest_timer.start)
    
    def start(self):
        if not self.focus_timer.isFinished():
            self.focus_timer.start()
        elif not self.rest_timer.isFinished():
            self.rest_timer.start()

    def pause(self):
        self.focus_timer.pause()
        self.rest_timer.pause()

    def reset(self):
        self.focus_timer.reset()
        self.rest_timer.reset()
        
    



# -- Basic UI Prototype --

'''
# For basic timer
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

# For Pomodoro Timer
window = tk.Tk()
pdtimer = PomodoroTimer("25/5", 25 * 60, 5 * 60, window)
flabel = tk.Label(pdtimer.window, textvariable = pdtimer.focus_display)
rlabel = tk.Label(pdtimer.window, textvariable = pdtimer.rest_display)
start_button = tk.Button(pdtimer.window, text = "Start", command = pdtimer.start)
pause_button = tk.Button(pdtimer.window, text = "Pause", command = pdtimer.pause)
reset_button = tk.Button(pdtimer.window, text = "Reset", command = pdtimer.reset)

flabel.pack()
rlabel.pack()
start_button.pack()
pause_button.pack()
reset_button.pack()

window.mainloop()
'''
