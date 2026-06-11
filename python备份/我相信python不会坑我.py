from PIL import Image
import numpy as np
with Image.open("这个这个.JPG") as img:
    data=np.array(img.convert('RGB'))
r, g, b=np.mean(data, axis=(0, 1))
print(f"平均rgb:({r}, {g}, {b})")