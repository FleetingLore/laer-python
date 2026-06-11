byte_data = b'\x01\x02\x03'
string_data = ''.join(f'{byte:02x}' for byte in byte_data)
print(len(byte_data))  # 输出: 010203
print(string_data)  # 输出: 010203