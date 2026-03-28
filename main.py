import pytesseract

from PIL import Image









def main():

    img = Image.open("/Users/st998/projects/BlacktopMatchRecorder/IMG_1082.JPG")
    print(f"Image size: {img.size}")
    print(f"Image mode: {img.mode}")
    text = pytesseract.image_to_string(img)
    print(text)


if __name__ == "__main__":
    main()