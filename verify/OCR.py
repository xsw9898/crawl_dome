# import tesserocr
# from PIL import Image
#
# image = Image.open(r'C:\Users\Administrator\Pictures\Camera Roll\v8.png')
# print(tesserocr.image_to_text(image))
#


import ddddocr

ocr = ddddocr.DdddOcr()

with open('v8.png', 'rb') as f:
    img_bytes = f.read()
res = ocr.classification(img_bytes)

print(res)
