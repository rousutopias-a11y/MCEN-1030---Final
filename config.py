import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

IMAGE_PATH = os.path.join(BASE_DIR, 'screaming bird.jpg')   # REPLACE_WITH_YOUR_IMAGE_PATH

WIDTH, HEIGHT = 640, 480
BRIGHTNESS_STEP, BRIGHTNESS_LIMIT = 5, 100   # change per frame, and max +/-
SAT_STEP, SAT_MIN, SAT_MAX = 0.05, 0.0, 3.0  # 0.0 = grayscale, 1.0 = normal

MODEL_URL = 'https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task'
MODEL_FILE = os.path.join(BASE_DIR, 'hand_landmarker.task')
PALM_POINTS = [0, 1, 5, 9, 13, 17]   # wrist + base of each finger