# =========================================================
# IMPORTS
# =========================================================
# streamlit  -> web app interface
# cv2        -> OpenCV image processing
# numpy      -> numerical operations
# matplotlib -> plotting histograms
# time       -> processing speed measurement
# PIL        -> image loading from uploads

import streamlit as st
import cv2
import numpy as np
import matplotlib.pyplot as plt
import time
from PIL import Image
from processing import (
    load_uploaded_image,
    load_local_image,
    resize_image,
    apply_canny,
    apply_sobel,
    apply_laplacian,
    compute_gradient_magnitude,
    compute_edge_mask,
    create_edge_overlay
)

from metrics import (
    compute_edge_density,
    compute_contrast,
    compute_edge_strength,
    compute_noise_estimate
)

# =========================================================
# PAGE CONFIGURATION
# =========================================================
# Sets webpage title and wide layout

st.set_page_config(
    page_title="Edge Detection Explorer",
    layout="wide"
)

# Main title shown at top of app
st.title("🔍 Interactive Edge Detection Explorer")

# Short project goal (helps assignment clarity)
st.info(
    "🎯 Goal: Explore how edge detection parameters affect "
    "results and noise sensitivity."
)

# Introductory description
st.markdown(
    "Upload an image or choose a sample image to compare "
    "different edge detection algorithms."
)

# =========================================================
# SIDEBAR CONTROLS
# =========================================================

st.sidebar.header("Controls")

# ---------------------------------------------------------
# IMAGE INPUT
# ---------------------------------------------------------

# Upload user image
uploaded_file = st.sidebar.file_uploader(
    "Upload image",
    type=["jpg", "jpeg", "png"]
)

st.sidebar.caption(
    "Tip: Use images under ~5MB for best performance and faster processing."
)

# Built-in demo images
sample_choice = st.sidebar.selectbox(
    "Or choose sample image",
    ["None", "Camera", "Coins", "Roses"]
)

# ---------------------------------------------------------
# ALGORITHM SELECTION
# ---------------------------------------------------------

algorithm = st.sidebar.selectbox(
    "Edge detector",
    ["Canny", "Sobel", "Laplacian"]
)

# =========================================================
# GAUSSIAN BLUR CONTROL
# =========================================================
# Blur smooths image before edge detection.
# This reduces noise sensitivity.

blur_amount = st.sidebar.slider(
    "Gaussian Blur Kernel Size",
    1, 15, 5, step=2
)

# Educational explanation shown under slider
st.sidebar.caption(
    """
    Controls how much the image is smoothed before edge detection.

    • Small values → preserves detail but keeps noise  
    • Large values → removes noise but may blur important edges

    Gaussian blur helps reduce noise before edge detection.
    """
)

# =========================================================
# ALGORITHM PARAMETERS
# =========================================================

# Default threshold values
low_thresh = 50
high_thresh = 150

# ---------------------------------------------------------
# CANNY PARAMETERS
# ---------------------------------------------------------

if algorithm == "Canny":

    # LOW THRESHOLD
    # Minimum edge strength required
    # to be considered a possible edge.

    low_thresh = st.sidebar.slider(
        "Low Threshold",
        0, 255, 50
    )

    st.sidebar.caption(
        """
        Minimum edge strength required to be considered a possible edge.

        • Lower threshold → more detected edges and more noise  
        • Higher threshold → fewer edges and cleaner output
        """
    )

    # HIGH THRESHOLD
    # Strong edge threshold.
    # Pixels above this are definitely kept.

    high_thresh = st.sidebar.slider(
        "High Threshold",
        0, 255, 150
    )

    st.sidebar.caption(
        """
        Strong edge threshold used to keep confident edges.

        • Lower threshold → more edges survive  
        • Higher threshold → only strongest edges remain

        Pixels between low and high thresholds are treated as weak edges.
        """
    )

    # Educational explanation of hysteresis
    st.sidebar.info(
        """
        Canny uses double-threshold hysteresis:

        • Strong edges are always kept  
        • Weak edges survive only if connected to strong edges  
        • Isolated weak edges are removed as noise
        """
    )

# ---------------------------------------------------------
# SOBEL / LAPLACIAN PARAMETERS
# ---------------------------------------------------------

kernel_size = 3

if algorithm in ["Sobel", "Laplacian"]:

    kernel_size = st.sidebar.slider(
        "Kernel Size",
        1, 7, 3, step=2
    )

    st.sidebar.caption(
        """
        Kernel size controls how edge gradients are computed.

        • Smaller kernels → sharper, more detailed edges  
        • Larger kernels → smoother edges and less noise sensitivity
        """
    )

    st.sidebar.info(
        """
        Sobel and Laplacian detect intensity changes differently:

        • Sobel computes directional gradients  
        • Laplacian detects rapid intensity changes equally in all directions

        Laplacian is usually more sensitive to noise.
        """
    )


# =========================================================
# IMAGE LOADING LOGIC
# =========================================================

# Decide image source:
# uploaded image OR sample image

if uploaded_file is not None:

    image = load_uploaded_image(uploaded_file)

elif sample_choice == "Camera":

    image = load_local_image("sample_images/cameraman.png")

elif sample_choice == "Coins":

    image = load_local_image("sample_images/coins.jpg")

elif sample_choice == "Roses":

    image = load_local_image("sample_images/roses.jpg")

else:

    st.warning(
        "Please upload an image or select a sample image."
    )

    st.stop()

# =========================================================
# RELIABILITY CHECK (INVALID INPUT HANDLING)
# =========================================================

if image is None or image.size == 0:
    st.error("Invalid image. Please upload a valid image file.")
    st.stop()

# Extra safety: ensure correct image format
if len(image.shape) != 3:
    st.error("Unsupported image format. Please use RGB images.")
    st.stop()

# =========================================================
# PERFORMANCE SAFETY (RESPONSIVENESS)
# =========================================================
# Ensures app runs smoothly on normal-sized images.

if image.shape[0] > 2000 or image.shape[1] > 2000:
    st.warning("Large image detected — resizing for performance.")


# =========================================================
# PREPROCESSING
# =========================================================

# Convert RGB image -> grayscale
# Edge detectors usually work on grayscale images.

gray = cv2.cvtColor(
    image,
    cv2.COLOR_RGB2GRAY
)

# Apply Gaussian blur to reduce noise
if blur_amount > 1:

    gray = cv2.GaussianBlur(
        gray,
        (blur_amount, blur_amount),
        0
    )


# =========================================================
# EDGE DETECTION EXECUTION
# =========================================================

# Start timer for performance metric
start_time = time.time()

# Run selected algorithm
if algorithm == "Canny":

    edges = apply_canny(
        gray,
        low_thresh,
        high_thresh
    )

elif algorithm == "Sobel":

    edges = apply_sobel(
        gray,
        kernel_size
    )

else:

    edges = apply_laplacian(
        gray,
        kernel_size
    )

# Compute processing time
processing_time = time.time() - start_time

# =========================================================
# METRICS COMPUTATION (FROM metrics.py)
# =========================================================

edge_density = compute_edge_density(edges)
contrast_score = compute_contrast(gray)
edge_strength = compute_edge_strength(edges)
noise_estimate = compute_noise_estimate(gray)

# =========================================================
# EDGE OVERLAY (FROM processing.py)
# =========================================================
# Creates a visual overlay of detected edges on original image.
# Helps users see WHERE edges are detected in context.

overlay = create_edge_overlay(image, edges)


# =========================================================
# RESULTS DISPLAY
# =========================================================

st.subheader("Results Overview (2×2 Comparison)")

# Create 2x2 layout
row1_col1, row1_col2 = st.columns(2)
row2_col1, row2_col2 = st.columns(2)

# ORIGINAL IMAGE
with row1_col1:

    st.markdown("### Original Image")

    st.image(
        image,
        use_container_width=True
    )

# GRAYSCALE IMAGE
with row1_col2:

    st.markdown("### Grayscale")

    st.image(
        gray,
        use_container_width=True,
        clamp=True
    )

# EDGE OUTPUT
with row2_col1:

    st.markdown(f"### {algorithm} Edges")

    st.image(
        edges,
        use_container_width=True,
        clamp=True
    )

# EDGE OVERLAY
with row2_col2:

    st.markdown("### Edge Overlay")

    st.image(
        overlay,
        use_container_width=True
    )


# =========================================================
# DIAGNOSTIC VIEWS (2x2 GRID)
# =========================================================

st.subheader("Diagnostic Views")

# Compute extra diagnostics
grad_mag = compute_gradient_magnitude(gray)
edge_mask = compute_edge_mask(edges)

# Create 2x2 layout
row1_col1, row1_col2 = st.columns(2)
row2_col1, row2_col2 = st.columns(2)

# ---------------------------------------------------------
# 1. INTENSITY HISTOGRAM
# ---------------------------------------------------------

with row1_col1:

    st.markdown("### Intensity Histogram")

    fig1, ax1 = plt.subplots()

    ax1.hist(gray.ravel(), bins=60, color="gray")

    ax1.set_xlabel("Pixel Intensity")
    ax1.set_ylabel("Frequency")

    st.pyplot(fig1)

# ---------------------------------------------------------
# 2. EDGE HISTOGRAM
# ---------------------------------------------------------

with row1_col2:

    st.markdown("### Edge Histogram")

    fig2, ax2 = plt.subplots()

    ax2.hist(edges[edges > 0], bins=60, color="red")

    ax2.set_xlabel("Edge Strength")
    ax2.set_ylabel("Frequency")

    st.pyplot(fig2)

# ---------------------------------------------------------
# 3. GRADIENT MAGNITUDE HEATMAP
# ---------------------------------------------------------

with row2_col1:

    st.markdown("### Gradient Magnitude Heatmap")

    st.caption(
        "Raw edge strength BEFORE thresholding."
    )

    st.image(
        grad_mag,
        use_container_width=True,
        clamp=True
    )

# ---------------------------------------------------------
# 4. EDGE MASK (BINARY VIEW)
# ---------------------------------------------------------

with row2_col2:

    st.markdown("### Edge Mask (Binary View)")

    st.caption(
        "Final detected edges (0 = no edge, 255 = edge)."
    )

    st.image(
        edge_mask,
        use_container_width=True,
        clamp=True
    )

# =========================================================
# METRICS DISPLAY
# =========================================================

st.subheader("Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Edge Density",
    f"{edge_density:.2%}"
)

col2.metric(
    "Processing Time",
    f"{processing_time:.4f}s"
)

col3.metric(
    "Contrast",
    f"{contrast_score:.2f}"
)

col4.metric(
    "Edge Strength",
    f"{edge_strength:.2f}"
)

# =========================================================
# METRICS COMPUTATION (FROM metrics.py)
# =========================================================

edge_density = compute_edge_density(edges)
contrast_score = compute_contrast(gray)
edge_strength = compute_edge_strength(edges)
noise_estimate = compute_noise_estimate(gray)

# =========================================================
# INTERPRETATION
# =========================================================

st.subheader("Info")

if algorithm == "Canny":

    st.info(
        "Canny produces sparse but high-quality edges. "
        "It suppresses noise while preserving important contours."
    )

elif algorithm == "Sobel":

    st.info(
        "Sobel highlights image gradients. "
        "It preserves detail but is more noise-sensitive."
    )

else:

    st.info(
        "Laplacian detects rapid intensity changes. "
        "It responds strongly to fine detail and noise."
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.caption(
    "Built with Streamlit + OpenCV for Image Analysis Assignment"
)