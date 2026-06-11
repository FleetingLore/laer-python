from PIL import Image
r = 0
g = 0
b = 0
a = 0

with open('test.chc', 'rb') as file: data = file.read()
st = [f'{byte:02x}' for byte in data]
cube = [[(0,0,0,0) for _ in range(13)] for _ in range(13)]
ind = 12
t = st[8*13*13*4 * 12]
for j in range(13):
    for i in range(13):
        rgba = t[8*4* (j + i * 13)]
        r = int(t[0:8])
        g = int(t[8:16])
        b = int(t[16:24])
        a = int(t[24,32])
        cube[j][i] = (r,g,b,a)

c = image.new("RGBA",(13,13),(0,0,0,0))
c.putdata([i for j in cube for i in j])
c.show()