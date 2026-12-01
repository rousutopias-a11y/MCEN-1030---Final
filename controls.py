from config import (WIDTH, HEIGHT, BRIGHTNESS_STEP, BRIGHTNESS_LIMIT,
                    SAT_STEP, SAT_MIN, SAT_MAX)

# The only thing we remember between frames.
state = {'brightness': 0, 'saturation': 1.0}


def get_quadrant(x, y):
    vertical = 'UPPER' if y < HEIGHT / 2 else 'LOWER'
    horizontal = 'LEFT' if x < WIDTH / 2 else 'RIGHT'
    return vertical + '_' + horizontal


def update_state(quadrant):
    if quadrant == 'UPPER_RIGHT':
        state['brightness'] = min(state['brightness'] + BRIGHTNESS_STEP, BRIGHTNESS_LIMIT)
    elif quadrant == 'LOWER_RIGHT':
        state['brightness'] = max(state['brightness'] - BRIGHTNESS_STEP, -BRIGHTNESS_LIMIT)
    elif quadrant == 'UPPER_LEFT':
        state['saturation'] = min(state['saturation'] + SAT_STEP, SAT_MAX)
    elif quadrant == 'LOWER_LEFT':
        state['saturation'] = max(state['saturation'] - SAT_STEP, SAT_MIN)


def is_maxed_out():
    return state['saturation'] >= SAT_MAX and state['brightness'] >= BRIGHTNESS_LIMIT