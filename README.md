Demonstration video:

https://youtu.be/mAgjYCERpjc

Tech Stack
- Python 3.x
- OpenCV (Computer Vision)
- LBPH Face Recognizer** (Local Binary Patterns Histograms)
-Numpy**

 ⚙️ How It Works
1. Data Collection: The system captures face samples from the webcam and stores them in a dataset.
2. Training: The model trains on the collected face data using the LBPH algorithm.
3. Recognition: The system scans the video feed in real-time. If a face matches the trained model with high confidence, "Access Granted" is displayed. Unknown faces trigger "Access Denied".

 How to Run
1. Install dependencies: `pip install opencv-python opencv-contrib-python numpy`
2. Run the training script to train the model.
3. Run the recognition script to start the system.
