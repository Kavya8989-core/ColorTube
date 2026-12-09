from backend.screen_capture import capture_screen
from backend.color_smoother import smooth_color
from backend.color_extractor import extract_colors

screen_data = capture_screen()
print("Image shape :",screen_data.shape)
print("Center pixel :",screen_data[540,960])



colors = extract_colors(screen_data)
print("Total colors : ", len(colors))
print("First led color : " ,colors[0])


import time

previous_colors = None
while True:
    screen_data = capture_screen()
    current_colors = extract_colors(screen_data)

    if previous_colors is None:
        previous_colors = current_colors

    else:
        smoothed_colors = smooth_color(previous_colors,current_colors)
        previous_colors = smoothed_colors
        print("Smoothed first LED:", smoothed_colors[0])

    time.sleep(0.1)

