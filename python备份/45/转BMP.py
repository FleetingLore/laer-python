from PIL import Image

# 打开PNG图像文件
png_image = Image.open('png.png')

# 将图像转换为BMP格式并保存
bmp_image = png_image.convert('RGB')  # 确保图像是RGB模式
bmp_image.save('bmp.bmp', 'BMP')
