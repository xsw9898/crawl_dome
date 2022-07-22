import tesserocr
from PIL import Image

image = Image.open(r'C:\Users\Administrator\Pictures\Camera Roll\v8.png')
print(tesserocr.image_to_text(image))
