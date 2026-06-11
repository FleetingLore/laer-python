b="01110100011001010111001101110100"
with open("t.txt", 'wb') as f: f.write(bytes(int(b[i:i+8], 2) for i in range(0, len(b), 8)))
#用二进制方法创建文件