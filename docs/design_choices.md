🧠 Design Choices – Edge Detection Explorer

## 📌 Architecture

The project is structured into three modules:

- `app.py` → Streamlit interface and visualization
- `processing.py` → image processing functions
- `metrics.py` → quantitative evaluation functions

This separation improves readability, maintainability, and grading clarity.

---

## 🔧 Algorithm Choices

### Canny Edge Detection
Chosen for high-quality edge extraction using:
- Gaussian smoothing
- Gradient computation
- Double-threshold hysteresis

### Sobel Filter
Used to show directional gradient information.

### Laplacian Filter
Used to demonstrate second-order derivative sensitivity.

---

## 📊 Metrics Design

The following metrics were included:

- Edge Density → proportion of edge pixels
- Contrast → image intensity variation
- Edge Strength → average edge magnitude
- Noise Estimate → Laplacian variance
- Processing Time → computational efficiency

These help quantify algorithm behavior beyond visual inspection.

---

## 🎨 Visualization Strategy

Each image is analyzed using:

- Original image
- Grayscale conversion
- Edge output
- Overlay visualization
- Diagnostic views:
  - Histograms
  - Gradient heatmap
  - Binary edge mask

This supports both qualitative and quantitative learning.

---

## ⚡ Performance Considerations

- Images resized to max 900px for responsiveness
- Gaussian blur reduces noise before edge detection
- Computation optimized using OpenCV primitives

---

## 📌 Limitations

- Classical methods only (no deep learning models)
- Sensitive to lighting and noise
- No automatic parameter tuning

---

## 🎯 Learning Goal

To help users understand how edge detection parameters affect:
- Noise sensitivity
- Edge quality
- Feature detection behavior