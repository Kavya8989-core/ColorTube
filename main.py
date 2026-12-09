from backend.screen_capture import capture_screen

screen_data = capture_screen()
print("Image shape :",screen_data.shape)
print("Center pixel :",screen_data[540,960])

from backend.color_extractor import extract_colors

colors = extract_colors(screen_data)
print("Total colors : ", len(colors))
print("First led color : " ,colors[0])
