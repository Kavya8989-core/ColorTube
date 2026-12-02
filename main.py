from backend.screen_capture import capture_screen

screen_data = capture_screen()
print("Image shape :",screen_data.shape)
print("Center pixel :",screen_data[540,960])
