# ✋ Virtual Air Drawing using Hand Gesture Recognition

A real-time **Computer Vision + Machine Learning** project that allows users to **draw or write in the air using finger movements**, without touching the screen or using a mouse.  
The system uses a webcam to detect hand gestures and displays the drawing directly on the screen.

---

## 📌 Project Overview

This project implements a **touchless air drawing system** using **hand gesture recognition**.  
It tracks the user’s hand landmarks in real time and maps finger movements to drawing actions on a virtual canvas.

The application is built using **Python, OpenCV, and MediaPipe**, making it lightweight, fast, and suitable for real-time interaction.

---

## 🎯 Features

- ☝️ Draw using **index finger**
- ✌️ Pause drawing using **index + middle finger**
- ✊ Clear the canvas using **fist gesture**
- 🤚 Change drawing color using **all fingers**
- 🎥 Real-time webcam-based interaction
- 🧠 ML-based hand landmark detection (MediaPipe)

---

## 🛠️ Technologies Used

- **Python**
- **OpenCV**
- **MediaPipe**
- **NumPy**
- **Webcam**

---

## 📂 Project Structure

virtual-air-drawing/
│
├── main.py # Main application logic
├── hand_tracking.py # Hand detection and gesture logic
├── requirements.txt # Required dependencies
└── README.md # Project documentation

---


---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/virtual-air-drawing.git
cd virtual-air-drawing
```
### 2️⃣ Install Dependencies
```
pip install -r requirements.txt

```
### 3️⃣ Run the Application
```
python main.py
```
---
## Gesture Controls
Gesture	Action
☝️ Index finger	Draw
✌️ Index + Middle finger	Pause drawing
✊ Fist	Clear screen
🤚 All fingers	Change color

---

## Use Cases

Touchless drawing and writing

Smart boards and presentations

Human–Computer Interaction (HCI)

Gesture-based interfaces

Educational and demo applications

---

## 🔮 Future Enhancements

Air-writing to text conversion (OCR)

Custom gesture classification using ML

Shape recognition

Multi-hand support

Save drawings as images
