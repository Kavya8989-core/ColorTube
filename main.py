from backend.screen_capture import capture_screen
from backend.color_smoother import smooth_color
from backend.color_extractor import extract_colors

screen_data = capture_screen()
print("Image shape :",screen_data.shape)
print("Center pixel :",screen_data[540,960])



colors = extract_colors(screen_data)
print("Total colors : ", len(colors))
print("First led color : " ,colors[0])


