"""Palm Tracker: the quadrant your palm is in controls the video.

    Upper left  = more saturation   Upper right = brighter
    Lower left  = less saturation   Lower right = darker

Max saturation AND max brightness swaps the feed for surprise image
Press q in the video window to quit.
"""
import cv2
import numpy as np

from config import IMAGE_PATH, WIDTH, HEIGHT
from hand_tracking import make_hand_detector, find_palm_center
from controls import state, get_quadrant, update_state, is_maxed_out
from effects import adjust_brightness, adjust_saturation
from drawing import draw_grid, draw_status


def load_substitute_image():
    image = cv2.imread(IMAGE_PATH)
    if image is None:
        print('Could not read', IMAGE_PATH, '- set IMAGE_PATH. Using a gray image instead.')
        image = np.full((HEIGHT, WIDTH, 3), 128, dtype=np.uint8)
    return cv2.resize(image, (WIDTH, HEIGHT))


def process_frame(frame, detector, substitute_image):
    frame = cv2.resize(frame, (WIDTH, HEIGHT))
    frame = cv2.flip(frame, 1)   # mirror so left/right feel natural

    center = find_palm_center(frame, detector)
    if center is not None:
        update_state(get_quadrant(*center))
        cv2.circle(frame, center, 6, (0, 0, 255), -1)

    if is_maxed_out():
        result = substitute_image.copy()
    else:
        result = adjust_brightness(frame, state['brightness'])
        result = adjust_saturation(result, state['saturation'])

    draw_grid(result)
    draw_status(result)
    return result


def main():
    detector = make_hand_detector()
    substitute_image = load_substitute_image()
    camera = cv2.VideoCapture(0)

    while True:
        ok, frame = camera.read()
        if not ok:
            print('Could not read from the webcam.')
            break
        cv2.imshow('Palm Tracker (q to quit)', process_frame(frame, detector, substitute_image))
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()


if __name__ == '__main__':
    main()