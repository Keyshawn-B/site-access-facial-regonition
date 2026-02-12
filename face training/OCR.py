from os import WCONTINUED, name
def extract_credential_data(image_path):
    import cv2
    import pytesseract
    import re

    from PIL.DdsImagePlugin import item

    image = cv2.imread(image_path)
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    text = pytesseract.image_to_string(rgb_image)
    found_dates = re.findall(r'\d{2}/\d{2}/\d{2}', text)
    found_names = re.findall(r'[A-Z]+ [A-Z]+', text)
    found_website = re.findall(r'\www\..+\.com', text)
    banned_words = ['SC', 'SE']
    real_name = "NOT FOUND" # Default value
    for name in found_names:
        if any(banned in name for banned in banned_words):
            continue
        real_name = name
        break
    print(real_name)
    print(found_website)
    print(found_dates)
    return real_name, found_website, found_dates
