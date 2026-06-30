# ✋ Hand Symbol Recognition using OpenCV

## 📌 Project Overview

This project is a real-time **Hand Symbol Recognition System** built using **Python**, **OpenCV**, and **NumPy**. It captures live video from a webcam, detects a hand inside a predefined Region of Interest (ROI), counts the number of visible fingers using contour analysis and convexity defects, and recognizes simple hand gestures.

The system displays the detected hand symbol along with a confidence score in real time.

---

# 🎯 Features

* Real-time webcam-based hand detection
* Skin color segmentation using HSV color space
* Finger counting using Convex Hull and Convexity Defects
* Recognition of common hand gestures
* Stable prediction using history smoothing
* Displays confidence percentage
* Easy to understand and modify
* Lightweight and fast

---

# 🛠 Technologies Used

* Python 3.x
* OpenCV
* NumPy
* Math
* Collections (deque)

---

# 📂 Project Structure

```
Hand-Symbol-Recognition/
│
├── hand_symbol.py      # Main Python source code
├── README.md           # Project documentation
└── requirements.txt    # Required libraries
```

---

# 📦 Required Libraries

Install the required libraries using pip:

```bash
pip install opencv-python numpy
```

---

# ▶️ How to Run

1. Install Python 3.
2. Install the required libraries.
3. Save the source code as:

```
hand_symbol.py
```

4. Run the program:

```bash
python hand_symbol.py
```

5. Allow webcam access.
6. Place your hand inside the blue square.
7. Press **ESC** to exit.

---

# 🧠 Working Principle

## Step 1: Capture Video

The webcam continuously captures live frames.

## Step 2: Flip Image

The frame is flipped horizontally to provide a mirror view.

## Step 3: Select ROI

Only the blue rectangle is processed to improve speed and accuracy.

## Step 4: Skin Detection

The ROI is converted from BGR to HSV color space.

Skin pixels are detected using predefined HSV ranges.

## Step 5: Noise Removal

A Gaussian Blur is applied to reduce image noise.

## Step 6: Contour Detection

Contours are extracted from the binary mask.

The largest contour is assumed to be the hand.

## Step 7: Finger Detection

The algorithm:

* Computes the Convex Hull
* Finds Convexity Defects
* Calculates the angle between defect points
* Counts valid finger gaps

Estimated fingers:

```
Finger Count = Gaps + 1
```

## Step 8: Prediction Smoothing

The last seven predictions are stored in a queue.

The most frequent prediction is selected as the final result.

This reduces flickering.

## Step 9: Display Output

The application displays:

* Recognized Symbol
* Confidence Percentage

---

# ✋ Supported Hand Symbols

| Fingers | Gesture       |
| ------- | ------------- |
| 0       | ✊ Fist        |
| 1       | ☝️ Pointing   |
| 2       | ✌️ Victory    |
| 3       | Three Fingers |
| 4       | Four Fingers  |
| 5       | ✋ Open Palm   |

---

# 🔍 Algorithm

1. Capture webcam frame.
2. Flip frame.
3. Extract ROI.
4. Convert ROI to HSV.
5. Apply skin color threshold.
6. Blur the mask.
7. Detect contours.
8. Select the largest contour.
9. Compute Convex Hull.
10. Find Convexity Defects.
11. Count finger gaps.
12. Smooth predictions using history.
13. Display symbol and confidence.

---

# 📈 Output

The application displays:

```
Symbol: ✋ Open Palm
Confidence: 96%
```

or

```
Symbol: ✌️ Victory
Confidence: 90%
```

---

# ⚙ Parameters Used

| Parameter    |     Value |
| ------------ | --------: |
| ROI Size     | 320 × 320 |
| Minimum Area |      6000 |
| History Size |  7 Frames |
| Blur Kernel  |     5 × 5 |

---

# 🚀 Future Improvements

* Machine Learning-based gesture recognition
* Deep Learning (CNN) model
* Dynamic gesture recognition
* Sign language recognition
* Virtual mouse control
* Virtual keyboard
* Volume and brightness control
* Gesture-based presentation control

---

# 📚 Learning Concepts

This project demonstrates:

* Computer Vision
* Image Processing
* HSV Color Space
* Contour Detection
* Convex Hull
* Convexity Defects
* Gesture Recognition
* OpenCV Programming
* Real-time Video Processing

---

# 👩‍💻 Author

**Pratiksha Pasarge**

Diploma in Computer Engineering

---

# 📄 License

This project is developed for educational and learning purposes. You are free to use and modify it for personal or academic use.
