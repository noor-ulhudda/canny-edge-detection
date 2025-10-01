import numpy as np
from PIL import Image
import os

def quantize_direction(theta):
    q = np.zeros_like(theta, dtype=np.uint8)
    # 0
    q[((theta >= 0) & (theta < 22.5)) | ((theta >= 157.5) & (theta < 202.5)) | ((theta >= 337.5))] = 0
    # 1
    q[((theta >= 22.5) & (theta < 67.5)) | ((theta >= 202.5) & (theta < 247.5))] = 1
    # 2
    q[((theta >= 67.5) & (theta < 112.5)) | ((theta >= 247.5) & (theta < 292.5))] = 2
    # 3
    q[((theta >= 112.5) & (theta < 157.5)) | ((theta >= 292.5) & (theta < 337.5))] = 3
    return q

def non_max_suppression(M, theta_q):
    h, w = M.shape
    Z = np.zeros((h, w), dtype=np.uint8)

    for i in range(1, h-1):
        for j in range(1, w-1):
            angle = theta_q[i, j]
            val = M[i, j]

            if angle == 0:
                if val >= M[i, j-1] and val >= M[i, j+1]:
                    Z[i, j] = val
            elif angle == 1:
                if val >= M[i-1, j+1] and val >= M[i+1, j-1]:
                    Z[i, j] = val
            elif angle == 2:
                if val >= M[i-1, j] and val >= M[i+1, j]:
                    Z[i, j] = val
            elif angle == 3:
                if val >= M[i-1, j-1] and val >= M[i+1, j+1]:
                    Z[i, j] = val
    return Z

def process_nms(img_dir, out_dir):
    for file in os.listdir(out_dir):
        if file.endswith("_M.png"):
            M_path = os.path.join(out_dir, file)
            dir_path = M_path.replace("_M.png", "_theta.png")


            if os.path.exists(dir_path):
                M = np.array(Image.open(M_path).convert("L"), dtype=np.uint8)
                theta = np.array(Image.open(dir_path).convert("L"), dtype=np.float32) / 255 * 360

                theta_q = quantize_direction(theta)
                NMS = non_max_suppression(M, theta_q)

                out_path = M_path.replace("_M.png", "_NMS.png")
                Image.fromarray(NMS).save(out_path)
