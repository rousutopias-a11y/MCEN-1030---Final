# MCEN-1030---Final
This repository is for a hand tracking program
# Palm Tracker

A Python webcam app that tracks the center of your palm and changes the video's brightness and color saturation in real time.

## Setup

Install the required packages:
```bash
pip install opencv-python numpy mediapipe
```

Keep all `.py` files and `screaming bird.jpg` in the main project folder. (`hand_landmarker.task` will download automatically into the same folder on the first run.)

## How to Run & Use

Start the program by running:
```bash
python all_together.py
```

Hold your hand up to the webcam so the red dot tracks the center of your palm. Move your palm into the four quadrants of the screen to adjust the video:

- **Top-Left (`MORE COLOR`):** Increases color saturation (up to `3.00x`)
- **Bottom-Left (`LESS COLOR`):** Decreases color saturation (down to `0.00x` black-and-white)
- **Top-Right (`BRIGHTER`):** Increases brightness (up to `+100`)
- **Bottom-Right (`DARKER`):** Decreases brightness (down to `-100`)
- **Easter Egg:** If both brightness (`+100`) and saturation (`3.00x`) reach their max at the same time, the video switches to `screaming bird.jpg` until you move your palm to a bottom quadrant to lower one of the settings.
- **Quit:** Press **`q`** to close the window.
