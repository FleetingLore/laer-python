import chardet

# Sample text with an unknown encoding
sample_text = b'\xc2\xae\xc2\xa9 Hello, World!'

# Detect the character encoding
result = chardet.detect(sample_text)

# Print the detected encoding and confidence level
encoding = result['encoding']
confidence = result['confidence']

print(f'Detected Encoding: {encoding}')
print(f'Confidence Level: {confidence * 100:.2f}%')

