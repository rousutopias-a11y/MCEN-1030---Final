# Frame size plus step sizes and limits for brightness/saturation
from config import (WIDTH, HEIGHT, BRIGHTNESS_STEP, BRIGHTNESS_LIMIT,
                    SAT_STEP, SAT_MIN, SAT_MAX)

# The only thing we remember between frames.
# brightness: 0 = normal; saturation: 1.0 = normal
state = {'brightness': 0, 'saturation': 1.0}


def get_quadrant(x, y):
    # y grows downward, so small y = upper half
    vertical = 'UPPER' if y < HEIGHT / 2 else 'LOWER'
    horizontal = 'LEFT' if x < WIDTH / 2 else 'RIGHT'
    return vertical + '_' + horizontal


def update_state(quadrant):
    # Nudge one value per frame; min()/max() keep it within limits
    if quadrant == 'UPPER_RIGHT':
        # Brighter
        state['brightness'] = min(state['brightness'] + BRIGHTNESS_STEP, BRIGHTNESS_LIMIT)
    elif quadrant == 'LOWER_RIGHT':
        # Darker
        state['brightness'] = max(state['brightness'] - BRIGHTNESS_STEP, -BRIGHTNESS_LIMIT)
    elif quadrant == 'UPPER_LEFT':
        # More saturated
        state['saturation'] = min(state['saturation'] + SAT_STEP, SAT_MAX)
    elif quadrant == 'LOWER_LEFT':
        # Less saturated
        state['saturation'] = max(state['saturation'] - SAT_STEP, SAT_MIN)


def is_maxed_out():
    # Both at max: triggers the surprise image
    return state['saturation'] >= SAT_MAX and state['brightness'] >= BRIGHTNESS_LIMIT