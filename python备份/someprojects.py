import numpy as np
from PIL import Image, ImageDraw

def save_image_chunks(i_, o_):
    with open(o_, 'wb') as file: file.write(np.array(Image.open(i_)).reshape(13, 16, 13, 16, -1).reshape(16 * 16, -1).tobytes())

def load_image_chunks(i_):
    with open(i_, 'rb') as file: data = np.frombuffer(file.read(), dtype=np.uint8)
    chunks = data.reshape(256, 169, 4)

    m = 7
    n = 7
    J = Image.new('RGBA', (208, 208), (0, 0, 0, 0))
    J0 = ImageDraw.Draw(J)
    for i in range(13):
        for j in range(13):
            chunk = chunks[i + j * 13]
            J0.rectangle((i * 16, j * 16, (i + 1) * 16, (j + 1) * 16), fill=tuple(chunk[0].tolist()))
    J.show()

save_image_chunks("0.PNG", "0.chc")
load_image_chunks("0.chc")
