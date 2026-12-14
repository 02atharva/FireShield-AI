# 🔥 FireShield AI
### Real-Time Fire and Smoke Detection Using Deep Learning

FireShield AI is a deep learning-based fire and smoke detection application developed using YOLO11n. It analyses images and videos to identify potential fire and smoke incidents and displays detection results with bounding boxes and confidence scores.

## Project Overview

Fire accidents can cause serious damage to life and property. Early identification of fire and smoke can help improve monitoring and response.

FireShield AI uses a trained YOLO11n object detection model to detect two classes:

- Fire
- Smoke

The project provides an interactive Streamlit web application for image and video analysis, detection statistics, and historical record management.

## Key Features

- Image-based fire and smoke detection.
- Video-based frame-by-frame detection.
- Bounding boxes and confidence scores.
- Adjustable detection confidence threshold.
- Dashboard with detection statistics and charts.
- SQLite-based detection history.
- CSV export of detection history.
- Downloadable processed images and videos.
- H.264-compatible processed video playback.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Deep Learning | YOLO11n, Ultralytics |
| Computer Vision | OpenCV |
| Frontend | Streamlit |
| Database | SQLite |
| Data Analysis | Pandas |
| Visualization | Plotly |
| Image Processing | Pillow |

## Dataset

**Dataset:** D-Fire

The dataset contains images annotated for fire and smoke detection.

- Training images: 13,776
- Validation images: 3,445
- Original held-out test images: 4,306

The model was trained using two classes:

1. Smoke
2. Fire

## Model Training

- Model: YOLO11n
- Pretrained weights: YOLO11n
- Epochs: 30
- Image size: 640 × 640
- Batch size: 16
- Training environment: Kaggle GPU (Tesla T4)

## Model Evaluation

Held-out test-set evaluation:

| Metric | Result |
|---|---:|
| Precision | 73.70% |
| Recall | 66.56% |
| mAP@50 | 73.67% |
| mAP@50-95 | 42.00% |

These results indicate that the model can identify fire and smoke patterns, although detection errors and missed objects remain possible.

## Project Structure

```text
FireShield_AI/
│
├── app.py
├── detector.py
├── database.py
├── best.pt
├── requirements.txt
├── README.md
│
└── fireshield.db
```

The database file is created automatically when the application initializes.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd FireShield_AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```powershell
.\venv\Scripts\Activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Application Modules

1. **Dashboard:** Displays detection statistics and visualizations.
2. **Image Detection:** Analyses uploaded images for fire and smoke.
3. **Video Detection:** Processes video frames and generates an annotated video.
4. **Detection History:** Stores and displays previous detection records.
5. **About Project:** Provides project information and model evaluation details.

## Limitations

- Model performance depends on image quality, lighting, camera angle, and environmental conditions.
- False positives and false negatives may occur.
- Video detection processes frames sequentially.
- The application is an academic prototype and is not a certified fire safety or emergency warning system.

## Future Scope

- Real-time CCTV camera integration.
- Email and SMS-based fire alerts.
- Model optimization for edge devices.
- Improved detection performance in challenging environments.
- Cloud-based monitoring and analytics.

## Author

Developed as an academic Deep Learning Project for CDAC BDA.

---

**FireShield AI – Intelligent Fire and Smoke Monitoring Using Deep Learning.**