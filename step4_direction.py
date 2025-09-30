# step4_direction.py
import numpy as np
from PIL import Image
import os

def compute_direction(fx, fy):
    # Compute gradient direction in radians
    theta = np.arctan2(fy.astype(np.float64), fx.astype(np.float64))

    # Convert to degrees and shift range
    theta_deg = np.degrees(theta) + 180  

    # Normalize to [0, 255] for visualization
    theta_min, theta_max = theta_deg.min(), theta_deg.max()
    if theta_max > theta_min:
        theta_norm = (theta_deg - theta_min) / (theta_max - theta_min) * 255
    else:
        theta_norm = np.zeros_like(theta_deg)

    return theta_norm.astype(np.uint8)

def process_direction(img_dir, out_dir):
    if not os.path.exists(out_dir):
        os.makedirs(out_dir)

    for file in os.listdir(out_dir):
        if file.endswith("_fx.png"):
            fx_path = os.path.join(out_dir, file)
            fy_path = os.path.join(out_dir, file.replace("_fx.png", "_fy.png"))

            if os.path.exists(fy_path):
                fx = np.array(Image.open(fx_path).convert("L"))
                fy = np.array(Image.open(fy_path).convert("L"))

                theta = compute_direction(fx, fy)

                theta_img = Image.fromarray(theta)
                theta_img.save(os.path.join(out_dir, file.replace("_fx.png", "_theta.png")))
