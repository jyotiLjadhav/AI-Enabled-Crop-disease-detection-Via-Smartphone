# 🌿 AI-Enabled Crop Disease Detection via Smartphone

An intelligent deep learning–based web application that detects plant leaf diseases from smartphone images using AI and Computer Vision.

---

# 📌 Problem Statement

Crop diseases significantly affect agricultural productivity and food quality.  
Farmers often struggle to identify plant diseases at an early stage due to:

- Lack of expert agricultural guidance
- Manual disease inspection methods
- Delay in disease diagnosis
- High crop loss caused by late treatment
- Difficulty accessing plant pathology experts in rural areas

Traditional disease detection methods are time-consuming, expensive, and less accessible for small-scale farmers.

Therefore, there is a need for an intelligent, fast, low-cost, and smartphone-based crop disease detection system.

---

# 💡 Proposed Solution

This project proposes an **AI-enabled smartphone-based crop disease detection system** using Deep Learning and Image Processing.

The system allows users to:

- Upload or capture plant leaf images using a smartphone
- Detect diseases automatically using a trained CNN model
- View prediction confidence scores
- Visualize infected regions using Grad-CAM heatmaps
- Receive weather-based farming suggestions
- Access the system through a simple web interface or Android APK

The solution helps farmers identify diseases quickly and take preventive actions at an early stage.

---

# 🎯 Objectives

- To develop a smart crop disease detection system using Deep Learning
- To classify plant leaf diseases accurately using CNN models
- To provide a user-friendly smartphone-based interface
- To reduce crop loss through early disease detection
- To integrate Explainable AI using Grad-CAM visualization
- To provide weather-aware agricultural recommendations
- To support offline UI functionality using PWA technology
- To create deployable Windows EXE and Android APK versions

---

## 📌 Features

✅ Upload plant leaf images from gallery  
✅ Capture images directly using smartphone camera  
✅ AI-powered disease prediction using CNN  
✅ Weather-based farming suggestions  
✅ Grad-CAM heatmap visualization (Explainable AI)  
✅ Interactive Three.js 3D backgrounds on the homepage and authentication pages
✅ Progressive Web App (PWA) support
✅ Windows EXE generation using PyInstaller  
✅ Android APK support using WebView wrapper  

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend Development |
| Flask | Web Framework |
| TensorFlow / Keras | Deep Learning Model |
| HTML / CSS / JavaScript | Frontend UI |
| Three.js | Interactive 3D homepage background |
| OpenCV | Image Processing |
| Grad-CAM | Explainable AI Visualization |
| PyInstaller | Windows EXE Packaging |
| Android Studio | APK Generation |

---

# 📂 Project Structure

```bash
Plant-Disease-Detection/
│
├── app.py
├── model.h5
├── requirements.txt
├── requirements-gradcam.txt
├── test_predict.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   ├── js/
│   ├── manifest.json
│   ├── service-worker.js
│   └── offline.html
│
├── Dataset/
│
├── packaging/
│   └── build_exe.ps1
│
└── android_webview/
```

---

# ⚙️ Installation Guide

## Clone Repository

```bash
git clone https://github.com/jyotiLjadhav/AI-Enabled-Crop-disease-detection-Via-Smartphone.git
```

## Navigate to Project Folder

```bash
cd AI-Enabled-Crop-disease-detection-Via-Smartphone
```

## Create Virtual Environment

```bash
python -m venv .venv
```

## Activate Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

## Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

# ▶️ Run Application

```bash
python app.py
```

Open browser:

```text
http://127.0.0.1:5000/
```

## Deploy on Render

This Flask application can be deployed from the included `render.yaml` Blueprint.

1. Install Git LFS, then add `model.h5` to Git LFS. The model is larger than GitHub's 100 MB per-file limit:

	```bash
	git lfs install
	git add .gitattributes
	git add -f model.h5
	```

2. Push the project to GitHub, making sure `model.h5` is included through Git LFS.
3. In Render, choose **New + > Blueprint**, connect the repository, and deploy.
4. In the Render service's environment settings, set `ADMIN_USERNAME` and `ADMIN_PASSWORD` if you need an admin account. Render generates `SECRET_KEY` automatically.

The free service filesystem is temporary, so uploaded images and SQLite records may be lost after a restart or redeploy. Use persistent storage before relying on retained records. TensorFlow may also need a Render instance with more memory if the free instance cannot load the model.

---

# 📱 PWA Support

- Offline UI functionality
- Installable mobile-like experience
- Faster loading using service workers

---

# 🖥️ Build Windows EXE

```powershell
powershell -ExecutionPolicy Bypass -File packaging/build_exe.ps1
```

---

# 🧠 AI Model Information

- Model Type: CNN (Convolutional Neural Network)
- Framework: TensorFlow / Keras
- Input: Plant Leaf Image
- Output: Disease Prediction

---

# 🚀 Future Enhancements

- Real-time live camera detection
- Multi-language support
- Cloud deployment
- Fertilizer recommendation system
- Voice assistant integration

---

# 👩‍💻 Developer

**Jyoti Jadhav**  

GitHub: https://github.com/jyotiLjadhav

---

# ⭐ Support

If you like this project, give it a ⭐ on GitHub!

---

# ✅ Quick Smoke Test

Run a quick model inference test:

```bash
python test_predict.py
```
