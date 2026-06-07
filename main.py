# https://stackoverflow.com/questions/1181464/controlling-mouse-with-python
# https://stackoverflow.com/questions/24072790/how-to-detect-key-presses
# https://pypi.org/project/opencv-python/


# loops:
from keybard import stop_check_loop
from searcher import vision_loop
from maose import click_loop, count_loop
import states

# basics:
import sys
import time

# Threading:
import threading

# MessageBox:
import tkinter as tk
from tkinter import messagebox

# Hide the main root window
#root = tk.Tk()
#root.withdraw()


def main():
    """Main"""
    print("Cookie Add Skipper!\nLeave the mouse on the skip button!!!")
    #confirm = messagebox.askokcancel("Confirm", "Do you want to proceed?")
    #if not confirm:
    #    return
    print("q - quit | p - pause/unpause")

    threading.Thread(target=click_loop, daemon=True).start()
    threading.Thread(target=vision_loop, daemon=True).start()
    threading.Thread(target=count_loop, daemon=True).start()
    threading.Thread(target=stop_check_loop, daemon=True).start()
    #root.mainloop()

    while states.running:
        time.sleep(0.1)

    sys.exit("Byeeeeeeeeee")


if __name__ == "__main__":
    main()

