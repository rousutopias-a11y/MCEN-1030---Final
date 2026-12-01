import os
import urllib.request

import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision

from config import MODEL_URL, MODEL_FILE, PALM_POINTS, WIDTH, HEIGHT


def make_hand_detector():
    if not os.path.exists(MODEL_FILE):
        urllib.request.urlretrieve(MODEL_URL, MODEL_FILE)
    options = vision.HandLandmarkerOptions(
        base_options=mp_python.BaseOptions(model_asset_path=MODEL_FILE),
        num_hands=1)
    return vision.HandLandmarker.create_from_options(options)


def find_palm_center(frame, detector):
    # Returns (x, y) in pixels, or None if no hand is visible.
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
    if not result.hand_landmarks:
        return None
    hand = result.hand_landmarks[0]
    x = np.mean([hand[i].x for i in PALM_POINTS]) * WIDTH
    y = np.mean([hand[i].y for i in PALM_POINTS]) * HEIGHT
    return int(x), int(y)