import cv2
import os
import numpy as np

face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
recognizer = cv2.face.LBPHFaceRecognizer_create()
def get_images_and_labels(filename):
    face_sample = []
    ids = []
    image_paths = [os.path.join(filename, f) for f in os.listdir(filename)]
    for image_path in image_paths:
        if not image_path.endswith(".jpg"):
            continue
    img = cv2.imread(image_path)
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(img_gray)
    id_number = int(image_path.split('.')[0].split('face ')[1])
    face_sample.append(img_gray)
    ids.append(id_number)
    return face_sample, ids
faces, ids = get_images_and_labels('data')
recognizer.train(faces, np.array(ids))
recognizer.save('trained.yml')
print("model trained ok")

