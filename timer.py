import random
import time
import tkinter as tk
import tkinter.font as tkfont


class Timer:
    def __init__(self, timer : int, timer_size : int = 20, timer_font : str = "Helvetica", timer_color : str = "#29C051", timer_background : str = "#000000", weird : bool = False):
        """
        timer : the timer in minutes
        timer_size : the timer font size
        timer_font : the timer font
        timer_color : the timer font color
        weird : allow the timer to do weird things (like freeze, double, ...)
        """
        self.timer = timer * 60
        self.timer_size = timer_size * 5
        self.timer_font = timer_font
        self.timer_color = timer_color
        self.timer_background = timer_background
        self.weird = weird

        self.original_timer = self.timer
        self.how_long_is_a_second : float = 1.0
        self.initialize_timer_window()

    def convert_seconds_to_string(self, seconds):
        # Calculate the hours, minutes, and seconds
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        seconds = seconds % 60
    
        # Convert the hours, minutes, and seconds to string format
        hours = str(hours).zfill(2)
        minutes = str(minutes).zfill(2)
        seconds = str(seconds).zfill(2)
    
        # If the hours are above or equal to one, include them in the output string
        if hours != "00":
            time_str = f"{hours}:{minutes}:{seconds}"
        else:
            time_str = f"{minutes}:{seconds}"
    
        # Return the string format of the hours, minutes, and seconds
        return time_str
    
    def update_timer(self):
        if self.weird:
            roll = random.randint(1,100)
            if roll == 1: # 1% twice as long
                # print("how_long_is_a_second doubled")
                self.how_long_is_a_second *= 2
            elif roll == 2: # 1% twice as fast
                # print("how_long_is_a_second halved")
                self.how_long_is_a_second /= 2
            elif 3 <= roll < 8: # 5% double
                # print("Timer doubled")
                self.timer = self.timer * 2
            elif 8 <= roll < 13: # 5% half
                # print("Timer halved")
                self.timer = self.timer // 2
            elif 13 <= roll < 18: # 5% freeze for 5 seconds
                # print("Timer frozen")
                time.sleep(int(self.how_long_is_a_second * 5))
            elif roll == 18: # 1% chance to reset the timer
                # print("Timer reset")
                self.timer = self.original_timer
            
        if self.timer <= 0:
            self.label.config(text="00:00")
            return

        self.timer -= 1
        self.root.title(f"How long is a second : {self.how_long_is_a_second}")
        # Update the geometry
        label_font = tkfont.Font(family=self.timer_font,size=self.timer_size)
        width = label_font.measure(self.convert_seconds_to_string(self.timer)) + 80
        height = label_font.metrics("linespace") + 30
        self.root.geometry(f"{width}x{height}")

        self.label.config(
            text=self.convert_seconds_to_string(self.timer)
        )

        self.root.after(int(self.how_long_is_a_second * 1000), self.update_timer)
        
    def initialize_timer_window(self):
        self.root = tk.Tk()
        self.root.title(f"How long is a second : {self.how_long_is_a_second}")
        
        # Calculate the required dimensions
        label_font = tkfont.Font(family=self.timer_font,size=self.timer_size)
        width = label_font.measure(self.convert_seconds_to_string(self.timer)) + 80
        height = label_font.metrics("linespace") + 30
        self.root.geometry(f"{width}x{height}")
        
        self.root.configure(background = "#000000")

        label_text = self.convert_seconds_to_string(self.timer)
        self.label = tk.Label(self.root, text=label_text, font=(self.timer_font, self.timer_size), fg=self.timer_color, bg=self.timer_background, justify="center")
        self.label.pack(expand=True, fill="both", anchor="center")

        self.root.after(1000, self.update_timer)
        
        self.root.mainloop()