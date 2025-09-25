# If you're on Windows, uncommnet and set the path:
#pytesseract .pytesseract .tesseract_cmd = r"C:\Program
#files;Tesseract-OCR;tesseract/exe

img = image.open("input.jpg")
text = pytesseract.image_to_string(img,lang="eng")
print(text)