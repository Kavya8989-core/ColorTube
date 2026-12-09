import numpy as np
def extract_colors(image , number_of_region = 50):
    height , width , channels = image.shape
    colors = []

    for i in range(number_of_region):
        start_x = i * width // number_of_region
        end_x = (i+1) * width // number_of_region
        region = image[: , start_x:end_x , :]
        average_color = np.mean(region, axis = (0,1))
        colors.append(average_color)
        
    return colors
    