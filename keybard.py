import states

import keyboard
import time

from tkinter import messagebox


def stop_check_loop():
    """Quit the program"""
    while states.running:
        if keyboard.is_pressed('q'):
            states.running = False
            # stop Tk
            #root.after(0, states.root.quit)
            #root.after(0, root.destroy)
            #messagebox.showinfo("Bye", "Program quits")
            break

        elif keyboard.is_pressed('p'):
            states.pause = not states.pause
            msg = f"{'un' if not states.pause else ''}paused".capitalize()
            while keyboard.is_pressed('p'):
                time.sleep(0.1)
            #messagebox.showinfo("Msg", msg)
            print(msg)

        time.sleep(0.05)

