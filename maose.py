import states

import time
import numpy as np

import mouse
import pyautogui

# Many monitors handling
import mss
sct = mss.MSS()


def click_loop():
    """Click the mouse"""
    while states.running:
        if states.click_mouse and not states.pause:
            mouse.click()
            states.click_mouse = False
            states.count += 1
            time.sleep(1.5)
        time.sleep(0.1)


def count_loop():
    """Check that click isn't over done"""
    while states.running:
        if states.count != 0:
            time.sleep(40)
            states.count = 0
        time.sleep(0.1)


def capture_mouse_region(height=44, width=84):
    """Get Skip button from second screen"""
    x, y = pyautogui.position()

    monitor = {
        "left": x - width//2,
        "top": y - height//2,
        "width": width,
        "height": height
    }

    img = np.array(sct.grab(monitor))
    return img[:, :, :3]  # remove alpha

