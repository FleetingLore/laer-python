from PIL import Image

I = Image.open("0.png")
print(I.getdata())


a = [[0 for _ in range(13)] for _ in range(13)]

data = []

for i in range(13):
    for j in range(13):
        a[i][j] = I.getpixel((i,j))
        data.append('{:08b}'.format(a[i][j][0]))
        data.append('{:08b}'.format(a[i][j][1]))
        data.append('{:08b}'.format(a[i][j][2]))
        data.append('{:08b}'.format(a[i][j][3]))

print(''.join(data))