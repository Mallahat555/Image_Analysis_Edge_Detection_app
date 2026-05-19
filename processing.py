import cv2
import numpy as np

# =========================================================
# IMAGE LOADING
# =========================================================

def load_uploaded_image(uploaded_file):
    try:
        from PIL import Image
        image = Image.open(uploaded_file).convert("RGB")
        return np.array(image)
    except:
        return None


def load_local_image(path):
    image = cv2.imread(path)
    if image is None:
        return None
    return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)


def resize_image(image, max_dim=900):
    h, w = image.shape[:2]
    scale = min(max_dim / h, max_dim / w)

    if scale < 1:
        image = cv2.resize(image, (int(w * scale), int(h * scale)))

    return image


# =========================================================
# EDGE DETECTION
# =========================================================

def apply_sobel(gray, ksize):
    gx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=ksize)
    gy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=ksize)
    return cv2.convertScaleAbs(cv2.magnitude(gx, gy))


def apply_laplacian(gray, ksize):
    lap = cv2.Laplacian(gray, cv2.CV_64F, ksize=ksize)
    return cv2.convertScaleAbs(lap)


def apply_canny(gray, low, high):
    return cv2.Canny(gray, low, high)


# =========================================================
# OVERLAY 
# =========================================================

def create_edge_overlay(image, edges):
    overlay = image.copy()
    kernel = np.ones((2, 2), np.uint8)
    edges_thick = cv2.dilate(edges, kernel, iterations=1)
    overlay[edges_thick > 0] = [255, 255, 255]
    return overlay


# =========================================================
# DIAGNOSTICS
# =========================================================

def compute_gradient_magnitude(gray):
    gx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    return np.sqrt(gx**2 + gy**2)


def compute_edge_mask(edges):
    return (edges > 0).astype(np.uint8) * 255