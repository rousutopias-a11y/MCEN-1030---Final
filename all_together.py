"""Palm Tracker: the quadrant your palm is in controls the video.

    Upper left  = more saturation   Upper right = brighter
    Lower left  = less saturation   Lower right = darker

Max saturation AND max brightness swaps the feed for surprise image
Press q in the video window to quit.
"""
# OpenCV handles webcam capture, image loading, and drawing; NumPy builds the fallback image
import cv2
import numpy as np

# Settings: path to the surprise image, plus the frame dimensions used throughout
from config import IMAGE_PATH, WIDTH, HEIGHT
# Hand detection helpers: build the detector and find the palm's pixel position in a frame
from hand_tracking import make_hand_detector, find_palm_center
# Shared state (brightness/saturation) and the logic that updates it based on palm position
from controls import state, get_quadrant, update_state, is_maxed_out
# Image effects applied to the video frames
from effects import adjust_brightness, adjust_saturation
# Overlay helpers: the quadrant grid lines and the on-screen status text
from drawing import draw_grid, draw_status


def load_substitute_image():
    # Try to load the surprise image from disk (returns None if the file can't be read)
    image = cv2.imread(IMAGE_PATH)
    if image is None:
        # Fall back to a plain gray image so the program still runs
        print('Could not read', IMAGE_PATH, '- set IMAGE_PATH. Using a gray image instead.')
        image = np.full((HEIGHT, WIDTH, 3), 128, dtype=np.uint8)
    # Match the video frame size so the two can be swapped seamlessly
    return cv2.resize(image, (WIDTH, HEIGHT))


def process_frame(frame, detector, substitute_image):
    # Standardize the frame size
    frame = cv2.resize(frame, (WIDTH, HEIGHT))
    frame = cv2.flip(frame, 1)   # mirror so left/right feel natural

    # Look for a palm; center is None if no hand is detected
    center = find_palm_center(frame, detector)
    if center is not None:
        # Work out which quadrant the palm is in and adjust brightness/saturation accordingly
        update_state(get_quadrant(*center))
        # Draw a red dot on the palm so the user can see what's being tracked
        cv2.circle(frame, center, 6, (0, 0, 255), -1)

    if is_maxed_out():
        # Both saturation and brightness are at max: show the surprise image instead of the feed
        result = substitute_image.copy()
    else:
        # Otherwise apply the current brightness and saturation levels to the live frame
        result = adjust_brightness(frame, state['brightness'])
        result = adjust_saturation(result, state['saturation'])

    # Overlay the quadrant grid and status info on top of whatever is being shown
    draw_grid(result)
    draw_status(result)
    return result


def main():
    # One-time setup: hand detector, surprise image, and webcam (device 0 = default camera)
    detector = make_hand_detector()
    substitute_image = load_substitute_image()
    camera = cv2.VideoCapture(0)

    while True:
        # Grab the next frame from the webcam
        ok, frame = camera.read()
        if not ok:
            # Stop if the camera fails or disconnects
            print('Could not read from the webcam.')
            break
        # Process the frame and display it in the window
        cv2.imshow('Palm Tracker (q to quit)', process_frame(frame, detector, substitute_image))
        # Check for a keypress every 1 ms; quit if it's 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Clean up: free the camera and close the window
    camera.release()
    cv2.destroyAllWindows()


# Only run main() when this file is executed directly, not when imported
if __name__ == '__main__':
    main()