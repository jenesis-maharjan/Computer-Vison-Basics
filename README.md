# 👁️ Computer Vision Basics

A beginner-friendly collection of computer vision projects using YOLOv8 and OpenCV. Includes object detection, custom watch detection, and real-time color detection.

## 📁 Projects Included

| Project | Description | Model |
|---------|-------------|-------|
| **Object Detector** | Detects 80+ common objects | YOLOv8n (pretrained) |
| **Watch Detector** | Detects classic & smart watches | Custom trained YOLO |
| **Color Detector** | Identifies RGB colors | OpenCV |

## 🚀 Features

- ✅ Real-time webcam detection
- ✅ 80+ object classes (COCO dataset)
- ✅ Custom watch detection (72.8% accuracy on classic watches)
- ✅ Live RGB color picking
- ✅ Adjustable confidence thresholds

## 🎮 Controls

| Key | Action |
|-----|--------|
| `q` | Quit |
| `s` | Screenshot |
| `+/-` | Confidence |

## 📊 Watch Detector Performance

| Class | Accuracy |
|-------|----------|
| Classic | 72.8% |
| Smart | 46.7% |

## 🛠️ Technologies

- YOLOv8, PyTorch, OpenCV, Python 3.8+

## 🚀 Quick Start

```bash
git clone https://github.com/YOUR_USERNAME/computer-vision-basics.git
cd computer-vision-basics
pip install -r requirements.txt
python yolo_detector.py      # 80-class detector
python watch_detector.py     # Watch detector
python color_detection.py    # Color detector
