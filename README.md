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

Start the program by only running:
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

- ## System Specifications

### Inputs & Outputs
* **Video Input:** Live webcam stream (`cv2.VideoCapture(0)`), resized to `640×480` and horizontally mirrored.
* **Tracking Input:** Single-hand palm center `(x, y)` calculated as the mean of 6 MediaPipe landmarks (`[0, 1, 5, 9, 13, 17]` -- wrist and finger bases).
* **Visual Output:** Real-time `640×480` display window featuring a 2×2 quadrant crosshair grid, corner labels, a red palm-center tracking dot, and live brightness/saturation status text.
* **Keyboard Control:** Press `q` to cleanly terminate the webcam feed and close the window.

### Control Parameters & Limits
| Quadrant | Control | Step Rate (per frame) | Min / Max Range | Default |
| :--- | :--- | :--- | :--- | :--- |
| **Upper-Left** (`MORE COLOR`) | Increase Saturation | `+0.05x` | `0.00x` – `3.00x` | `1.00x` |
| **Lower-Left** (`LESS COLOR`) | Decrease Saturation | `-0.05x` | `0.00x` – `3.00x` | `1.00x` |
| **Upper-Right** (`BRIGHTER`) | Increase Brightness | `+5` | `-100` – `+100` | `0` |
| **Lower-Right** (`DARKER`) | Decrease Brightness | `-5` | `-100` – `+100` | `0` |

### Edge-Case & State Rules
* **No Hand Detected:** Holds current brightness and saturation values steady (prevents erratic jumps if tracking flickers).
* **Max-Out Trigger:** When both Brightness (`+100`) and Saturation (`3.00x`) reach their upper limits simultaneously, the live feed is replaced by `screaming bird.jpg` until the palm moves into a lower quadrant to reduce either value.
* **Missing Asset Fallback:** If `screaming bird.jpg` is missing from the project directory, the app falls back to a solid gray `640×480` frame without crashing.

### File Architecture
* `all_together.py` -- Main entry point and real-time OpenCV display loop.
* `config.py` -- Global constants (resolution, step sizes, parameter limits, landmark IDs, file paths).
* `hand_tracking.py` -- MediaPipe `HandLandmarker` wrapper and palm-center coordinate calculation.
* `controls.py` -- Quadrant detection, state updates, min/max clamping, and max-out condition checks.
* `effects.py` -- Pixel-level brightness (`int16` overflow-safe) and HSV saturation filters.
* `drawing.py` -- HUD overlay rendering (center crosshairs, quadrant labels, and live status readout).
