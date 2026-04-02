import pytesseract
import cv2
import numpy as np
from PIL import Image









def main():

    img = Image.open("/Users/st998/projects/BlacktopMatchRecorder/IMG_1082.JPG")

    print(f"Image size: {img.size}")
    print(f"Image mode: {img.mode}")


    cv_img = np.array(img)

    cv_img = cv2.cvtColor(cv_img, cv2.COLOR_RGB2BGR)

    print(cv_img)

    # pil_img  = Image.fromarray(cv_img)















    # text = pytesseract.image_to_string(pil_img)
    # print(text)


if __name__ == "__main__":
    main()