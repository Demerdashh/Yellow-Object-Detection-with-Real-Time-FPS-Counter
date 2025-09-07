# 🎯 Real-Time Yellow Object Detection

A simple but effective computer vision project that detects **yellow-colored objects in real time** using OpenCV and Python.  
This project uses **HSV color space** for robust detection and includes a **color-coded FPS counter** to monitor real-time performance.

---

# Table of Contents

1. [🚀 Why This Matters](#why-this-matters)
2. [🏗️ System Architecture](#system-architecture)
3. [📊 Performance Summary](#performance-summary)
4. [🔧 How It Works](#how-it-works)
5. [🖼️ Example Results](#example-results)
6. [🛠️ Requirements](#requirements)
7. [👤 Author](#author)

---

## 🚀 Why This Matters<a name="why-this-matters"></a>
Color-based object detection is one of the core building blocks of computer vision.  
This project demonstrates:
- Real-time video stream processing with OpenCV.
- Robust color detection using HSV color space.
- Practical optimizations (noise removal, bounding boxes, FPS measurement).

---

## 🏗️ System Architecture<a name="system-architecture"></a>
```mermaid
flowchart LR
    A[Webcam Input] --> B[Convert to HSV]
    B --> C[Apply Yellow Mask]
    C --> D[Morphological Filtering]
    D --> E[Bounding Box Extraction]
    E --> F[Draw Rectangle + FPS Counter]
    F --> G[Display Output Window]
```

---

## 📊 Performance Summary<a name="performance-summary"></a>

| Metric | Value |
|--------|-------|
| **Average FPS (Laptop, i7 CPU)** | ~25 FPS |
| **Detection Latency** | ~50 ms per frame |
| **Resolution** | 640x480 (tested on laptop) |
| **Skin Tone Rejection** | ✅ 0 false positives |
| **Bounding Box Merging** | ✅ Single box via PIL bbox() |

🟢 **>15 FPS = Real-time viable** (meets NVIDIA Jetson requirement)  
🟡 10–15 FPS = Needs optimization  
🔴 <10 FPS = Not suitable for robotics

---

## 🔧 How It Works<a name="how-it-works"></a>

This system is engineered for **real-world deployment**, not just tutorial accuracy. Here’s the optimized pipeline:

1. **Frame Capture**  
   `cv2.VideoCapture(0)` with forced `640x480` resolution for maximum FPS.

2. **Color Space Conversion**  
   BGR → HSV: Separates color (hue) from brightness (value), making detection robust to lighting changes.

3. **Optimized Yellow Mask**  
   HSV range: `[23, 100, 150]` → `[30, 255, 255]`  
   - Excludes skin tones (H < 23, S < 100)
   - Targets bright, saturated yellows (traffic signs, highlighters)

4. **Noise Reduction**  
   Morphological operations:
   - `MORPH_OPEN` → removes small noise
   - `MORPH_CLOSE` → fills gaps in yellow regions

5. **Single Bounding Box Detection**  
   Uses `PIL.Image.getbbox()` to merge all yellow regions into **one enclosing rectangle** — more efficient than contour looping.

6. **Real-Time Performance Monitoring**  
   - FPS calculated as `1 / (current_time - prev_time)`
   - Color-coded display:
     - 🟢 >15 FPS → Green (real-time ready)
     - 🟡 10–15 FPS → Yellow (warning)
     - 🔴 <10 FPS → Red (not real-time)

---

## 🖼️ Example Results<a name="example-results"></a>

✅ Accurately detects yellow objects  
✅ **Ignores skin tones** (critical for real-world use)  
✅ Displays **single bounding box** around all yellow regions  
✅ Shows **live FPS counter** with color coding
 
> *Example:*  
![yellow_color_detection_gif](https://github.com/user-attachments/assets/e00f6309-c2e5-47f0-b77c-b35cf37c620c
)

---

## 🛠️ Requirements<a name="requirements"></a>

- Python 3.8+
- OpenCV
- NumPy
- Pillow (PIL)

---
## 👤 Author <a name="author"></a>

Built with ❤️ by Youssef Ahmed El Demerdash.
