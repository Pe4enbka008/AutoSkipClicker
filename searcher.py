from maose import capture_mouse_region
import states

import time
import numpy as np

from PIL import Image
import cv2


def vision_loop():
    """Check 80 pixels around the button for skip button"""
    while states.running:
        if states.click_mouse or states.pause or states.count == 2:
            time.sleep(0.05)
            continue

        img = capture_mouse_region()
        img_np = np.array(img)
        mask, ellipse = find_dark_pill(img_np)

        if mask is not None:
            gray = cv2.cvtColor(img_np, cv2.COLOR_BGR2GRAY)
            if detect_white_text(gray, mask):
                states.click_mouse = True
                time.sleep(1)
        time.sleep(0.1)


def find_dark_pill(img):
    """Detect a dark rounded rectangle (pill) on a lighter background."""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Threshold: isolate DARK regions (pill is darker than teal background)
    _, thresh = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY_INV)  # invert: dark → white

    # Clean up noise
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    thresh = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
    thresh = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)

    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for c in contours:
        area = cv2.contourArea(c)
        if area < 300:
            continue

        x, y, w, h = cv2.boundingRect(c)

        # Pill buttons are wider than tall
        aspect_ratio = w / h if h > 0 else 0
        if not (1.5 < aspect_ratio < 6.0):
            continue

        # Should fill most of its bounding box (solid shape)
        fill_ratio = area / (w * h)
        if fill_ratio < 0.6:
            continue

        mask = np.zeros(gray.shape, dtype=np.uint8)
        cv2.drawContours(mask, [c], -1, 255, -1)
        return mask, (x, y, w, h)

    return None, None


def detect_white_text(gray, mask):
    """Check that interior contains bright pixels (white text) on a dark pill."""
    # Mean brightness inside should be low (dark pill)
    mean_brightness = cv2.mean(gray, mask=mask)[0]
    if mean_brightness > 130:  # too bright → not a dark pill
        return False

    # There should be bright pixels inside (the text)
    inside = cv2.bitwise_and(gray, gray, mask=mask)
    white_ratio = np.sum(inside > 180) / np.sum(mask > 0)
    return white_ratio > 0.02

