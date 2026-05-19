# =========================================================
# IMPORTS
# =========================================================

import numpy as np
import cv2


# =========================================================
# METRICS
# =========================================================

def compute_edge_density(edges):
    return np.mean(edges > 0)

def compute_contrast(gray):
    return np.std(gray)

def compute_edge_strength(edges):
    return np.mean(edges)

def compute_noise_estimate(gray):
    return np.std(cv2.Laplacian(gray, cv2.CV_64F))