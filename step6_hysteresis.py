# step6_hysteresis.py
import numpy as np
from PIL import Image
import os

def hysteresis_thresholding(img, Th, Tl):
    h, w = img.shape
    strong = 255
    weak = 75

    res = np.zeros((h, w), dtype=np.uint8)

    strong_i, strong_j = np.where(img >= Th)
    weak_i, weak_j = np.where((img < Th) & (img >= Tl))

    res[strong_i, strong_j] = strong
    res[weak_i, weak_j] = weak

    # Recursive edge tracking
    def follow_edges(i, j):
        for di in [-1, 0, 1]:
            for dj in [-1, 0, 1]:
                if di == 0 and dj == 0:
                    continue
                ni, nj = i + di, j + dj
                if 0 <= ni < h and 0 <= nj < w:
                    if res[ni, nj] == weak:
                        res[ni, nj] = strong
                        follow_edges(ni, nj)

    for i in range(1, h-1):
        for j in range(1, w-1):
            if res[i, j] == strong:
                follow_edges(i, j)

    # Remove leftover weak pixels
    res[res != strong] = 0

    return res

def process_hysteresis(out_dir, Th, Tl):
    for file in os.listdir(out_dir):
        if file.endswith("_NMS.png"):
            nms_path = os.path.join(out_dir, file)
            NMS = np.array(Image.open(nms_path).convert("L"))

            final = hysteresis_thresholding(NMS, Th, Tl)

            final_img = Image.fromarray(final)
            final_img.save(os.path.join(out_dir, file.replace("_NMS.png", f"_Final_{Th}_{Tl}.png")))
