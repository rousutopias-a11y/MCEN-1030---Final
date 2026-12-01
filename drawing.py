import cv2

# Frame size
from config import WIDTH, HEIGHT
# Shared brightness/saturation values
from controls import state

# Quadrant labels as (text, x, y), placed in each quadrant's top-left corner
LABELS = [('MORE COLOR', 8, 20), ('BRIGHTER', WIDTH // 2 + 8, 20),
          ('LESS COLOR', 8, HEIGHT // 2 + 20), ('DARKER', WIDTH // 2 + 8, HEIGHT // 2 + 20)]


def draw_grid(frame):
    # White lines splitting the frame into four quadrants
    cv2.line(frame, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), (255, 255, 255), 1)
    cv2.line(frame, (0, HEIGHT // 2), (WIDTH, HEIGHT // 2), (255, 255, 255), 1)
    # Label each quadrant
    for text, x, y in LABELS:
        cv2.putText(frame, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)


def draw_status(frame):
    # Show current values at the bottom (%+d adds a +/- sign)
    text = 'Brightness: %+d   Saturation: %.2fx' % (state['brightness'], state['saturation'])
    cv2.putText(frame, text, (8, HEIGHT - 12), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 2)