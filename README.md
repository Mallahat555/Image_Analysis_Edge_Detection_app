1. Project Summary

# 🔍 Edge Detection Explorer (Streamlit + OpenCV)

## 📌 Project Summary

This project is an interactive Streamlit application that demonstrates and compares classical edge detection methods in image processing, including:

- Canny Edge Detection
- Sobel Filter
- Laplacian Filter

The goal is to help users understand how parameters such as blur, thresholds, and kernel size affect edge detection results, noise sensitivity, and image structure.

The app includes real-time parameter tuning, visual diagnostics, and quantitative metrics.

---

## 🚀 Features

- Upload your own image or use sample images
- Interactive parameter controls:
  - Gaussian blur
  - Low/high thresholds (Canny)
  - Kernel size (Sobel/Laplacian)
- Side-by-side visualization
- Diagnostic views:
  - Histograms
  - Gradient heatmap
  - Binary edge mask
- Quantitative metrics:
  - Edge density
  - Contrast
  - Edge strength
  - Processing time
  - Noise estimate

---

2. How to Run Locally

#Clone repository
```bash
git clone https://github.com/Mallahat555/Image_Analysis_Edge_Detection_app
cd edge_detection_app

Install dependencies
pip install -r requirements.txt

Run Streamlit app
streamlit run app.py

3. Live Demo on Hugging Face Space

https://huggingface.co/spaces/<YOUR_USERNAME>/<YOUR_SPACE_NAME>

## 📸 Screenshots

### When the app starts

![Start](./screenshots/Start.png)

### Choose input image

![Input selection](./screenshots/Side_contor_choose_image.png)

### Edge detection method

![Edge detection](./screenshots/Side_controls_edge_detection.png)

### Gaussian blur and thresholds

![Threshold controls](./screenshots/Sidecontrol_tresholds.png)

### Processing view

![Processing](./screenshots/original_image_vs_processed_Canny.png)

### Diagnostics

![Diagnostics](./screenshots/histograms.png)

### Metrics

![Metrics](./screenshots/metrics.png)


5. Known limitations
Known Limitations
Performance decreases with very large images (>5MB)
Classical methods are sensitive to noise
No deep learning-based edge detection included
Web app is CPU-based (no GPU acceleration)

6. Design choices

Detailed explanation:
See docs/design_choices.md

Key decisions:

Modular structure (app / processing / metrics separation)
OpenCV used for efficient classical image processing
Streamlit used for interactive UI simplicity
Metrics included to quantify edge behavior
Visual diagnostics added for interpretability