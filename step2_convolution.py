import numpy as np
from PIL import Image
import os

def convolve2d(image, kernel):
    kh, kw = kernel.shape
    pad_h, pad_w = kh // 2, kw // 2

    padded = np.pad(image, ((pad_h, pad_h), (pad_w, pad_w)), mode="edge")
    h, w = image.shape
    output = np.zeros((h, w))

    for i in range(h):
        for j in range(w):
            region = padded[i:i+kh, j:j+kw]
            output[i, j] = np.sum(region * kernel)

    return output

def apply_masks(img_array, Gx, Gy):
    fx = convolve2d(img_array, Gx)
    fy = convolve2d(img_array, Gy)
    return fx, fy

def normalize_gradient(arr):
    arr = arr.astype(float)
    max_val = np.max(np.abs(arr))
    if max_val == 0:
        return np.zeros_like(arr, dtype=np.uint8)
    arr = (arr / max_val) * 127 + 128   # map [-max,max] → [0,255], centered at 128
    return arr.astype(np.uint8)

def process_images(img_dir, out_dir, Gx, Gy):
    if not os.path.exists(out_dir):
        os.makedirs(out_dir)

    for file in os.listdir(img_dir):
        if file.lower().endswith((".jpg", ".png", ".jpeg", ".tif")):
            img_path = os.path.join(img_dir, file)
            img = Image.open(img_path).convert("L")   # grayscale
            img_array = np.array(img)

            fx, fy = apply_masks(img_array, Gx, Gy)

            # normalize before saving
            fx_img = Image.fromarray(normalize_gradient(fx))
            fy_img = Image.fromarray(normalize_gradient(fy))

            fx_img.save(os.path.join(out_dir, f"{os.path.splitext(file)[0]}_fx.png"))
            fy_img.save(os.path.join(out_dir, f"{os.path.splitext(file)[0]}_fy.png"))
