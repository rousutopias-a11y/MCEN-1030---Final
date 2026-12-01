import cv2
import numpy as np


def adjust_brightness(frame, amount):
    # Add `amount` to every pixel (int16 avoids overflow), then clamp to 0-255.
    return np.clip(frame.astype(np.int16) + amount, 0, 255).astype(np.uint8)


def adjust_saturation(frame, level):
    # Convert to HSV, scale the S (saturation) channel, convert back.
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * level, 0, 255)
    return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)