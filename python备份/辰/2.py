from PIL import Image, ImageDraw

原图 = Image.open("example.png")
扩图 = Image.new('RGB', (3880, 3880), (0, 0, 0, 0))

笔刷 = ImageDraw.Draw(扩图)
for 列 in range(193):
    for 行 in range(193):
        笔刷.rectangle([16*列,16*行,16*(列+1),16*(行+1)], fill = 原图.getpixel((i, j)))
        
扩土.show()