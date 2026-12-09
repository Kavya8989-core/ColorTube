import numpy as np

def smooth_color(previous_colors , current_colors):
    previous_colors = np.array(previous_colors)
    current_colors = np.array(current_colors)
    smoothed = previous_colors * 0.8 + current_colors * 0.2

    return smoothed