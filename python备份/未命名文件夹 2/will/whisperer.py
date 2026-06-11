from PIL import Image

graph = Image.open("test.png")
pixels = [[[(0, 0, 0, 0) for _ in range(13)] for _ in range(13)] for _ in range(256)]
for n in range(16):
    for m in range(16):
        for j in range(13):
            for i in range(13):
                pixels[m + n * 16][j][i] = graph.getpixel((i + 13 * m, j + 13 * n))

data = []
for n in range(16):
    for m in range(16):
        for j in range(13):
            for i in range(13):
                for u in range(4):
                    data.append(f"{pixels[m + n * 16][j][i][u]:02x}".encode())

with open('test.chc', 'wb') as file: file.writelines(data)