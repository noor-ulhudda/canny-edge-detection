import numpy as np
from PIL import Image
import os

def compute_magnitude(fx, fy, scale):
    # Compute gradient magnitude (use raw values if possible)
    M = np.sqrt(fx.astype(np.float64)**2 + fy.astype(np.float64)**2)

    # Scale down by the same factor used in masks
    M = M / scale

    # Normalize to [0, 255]
    M_min, M_max = M.min(), M.max()
    if M_max > M_min:
        M = (M - M_min) / (M_max - M_min) * 255
    else:
        M = np.zeros_like(M)

    return M.astype(np.uint8)

def process_magnitude(img_dir, out_dir, scale):
    if not os.path.exists(out_dir):
        os.makedirs(out_dir)

    for file in os.listdir(out_dir):
        if file.endswith("_fx.png"):
            fx_path = os.path.join(out_dir, file)
            fy_path = os.path.join(out_dir, file.replace("_fx.png", "_fy.png"))

            if os.path.exists(fy_path):
                # Load as float instead of uint8 to avoid losing precision
                fx = np.array(Image.open(fx_path).convert("L"), dtype=np.float64)
                fy = np.array(Image.open(fy_path).convert("L"), dtype=np.float64)

                # Shift them back to [-1, 1] range since they were saved grey-centered
                fx = (fx - 128) / 127
                fy = (fy - 128) / 127

                M = compute_magnitude(fx, fy, scale)

                M_img = Image.fromarray(M)
                M_img.save(os.path.join(out_dir, file.replace("_fx.png", "_M.png")))
