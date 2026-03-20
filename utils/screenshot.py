import os
from datetime import datetime

def capture_screenshot(driver, name):

    folder = "screenshots"

    if not os.path.exists(folder):
        os.makedirs(folder)

    time = datetime.now().strftime("%Y%m%d_%H%M%S")

    path = f"{folder}/{name}_{time}.png"

    driver.save_screenshot(path)

    return path