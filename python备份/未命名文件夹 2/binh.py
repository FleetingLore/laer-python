#0-255整数转字节
def int_to_byte(number):
    return bytes([number])

#字节转0-255整数
def byte_to_int(byte):
    return int.from_bytes(byte, 'big') % 256

#将列表内若干个字节合并
def creat_bytes(data):
    return bytes(data)
print(creat_bytes([int_to_byte(16),int_to_byte(18),int_to_byte(191)]))

#将字节存储到文件