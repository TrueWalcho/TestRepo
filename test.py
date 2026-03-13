# Installs the lib
pip install Pillow

# Imports image module
from PIL import Image

# Loab the image you want
img = Image.open("")

# Function for coverting the image to pure black and white
def black_and_white(img):
    img = img.convert("L")
    pixels = img.load()
    
    for i in range(img.width):
        for j in range(img.height):
            if pixels[i, j] >= 125:
                pixels[i, j] = 255
            else:
                pixels[i, j] = 0
    return img

#