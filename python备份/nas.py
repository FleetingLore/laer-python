raster1 = Image.open("1.png")
raster2 = Image.open("2.png")
raster3 = Image.open("3.png")
for j in range(16):
    for i in range(16):
        up[j][i] = raster1.getpixel((i, j))
        left[j][i] = raster2.getpixel((i, j))
        right[j][i] = raster3.getpixel((i, j))
