from OCR import extract_credential_data
import cv2
import numpy as np

# Load pre trained face cascade
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
recognizer = cv2.face.LBPHFaceRecognizer_create()

# Load trainer script
recognizer.read('/Users/keyshawnbraxton/PycharmProjects/PythonProject6/face training/trained.yml')

# Start webcam
cap = cv2.VideoCapture(0)

# Init variables
scan_done = False
message = "Scanning..."
color = (255, 255, 255)
font = cv2.FONT_HERSHEY_SIMPLEX

while True:
    ret, frame = cap.read()

    # Resize for performance if needed
    # width = int(frame.shape[1] * 0.5)
    # height = int(frame.shape[0] * 0.5)
    # frame = cv2.resize(frame, (width, height), interpolation=cv2.INTER_AREA)

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 13)

    if len(faces) == 0:
        scan_done = False
        message = "Scanning..."
        color = (255, 255, 255)
        empty_frames_count = 0

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        roi_gray = gray[y:y + h, x:x + w]

        # Identify person
        person, confidence = recognizer.predict(roi_gray)

        # Print debug info
        print(f"Person: {person}, Confidence: {confidence}")

        # If confident and haven't scanned yet
        if person == 2305 and confidence < 50 and not scan_done:
            # Run OCR
            real_name, found_dates, found_website = extract_credential_data(
                '/Users/keyshawnbraxton/PycharmProjects/PythonProject6/face training/credentials.jpg')
            scan_done = True

            # Check name
            if "KEYSHAWN" in real_name:
                message = "ACCESS GRANTED: " + real_name
                color = (0, 255, 0)  # Green
        elif not scan_done:  # This runs for anyone else
            message = "ACCESS DENIED"
            color = (0, 0, 255)

        # DRAW TEXT
        cv2.putText(frame, message, (x, y - 10), font, 1, color, 2)

    cv2.imshow('Video', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

