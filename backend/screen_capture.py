import numpy as np
import mss

def capture_screen():
    with mss.mss() as screen:
        monitor = screen.monitors[1]
        screenshot = screen.grab(monitor)
        image = np.array(screenshot)
        image = image[:,:,:3][:,:,::-1]

        return image