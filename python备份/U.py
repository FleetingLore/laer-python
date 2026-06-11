import cv2
import os

with open("N",'r') as file: n = int(file.read())
n+=1
with open("N",'w') as file: file.write(str(n))

# 图片文件夹路径
io = 'H/'
# 输出视频文件的路径
vp = f'n.avi'

# 读取图片并创建视频的参数
fr = 60  # 每秒帧数，这里设置为60帧，即1秒的视频
fw = 640  # 视频宽度
fh = 480  # 视频高度

# 创建一个VideoWriter对象
ot = cv2.VideoWriter(vp, cv2.VideoWriter_fourcc(*'DIVX'), fr, (fw, fh))

# 遍历文件夹中的所有图片
for i in range(1, 61):  # 假设有60张图片，从1到60编号
    # 构造图片文件名
    fn = f"{i}.png"
    # 构造图片的完整路径
    ip = os.path.join(io, fn)
    
    # 读取图片
    ig = cv2.imread(ip)
    
    # 如果图片读取成功
    if ig is not None:
        # 写入帧到视频
        ot.write(ig)
    else:
        print(f"Error: Image {fn} not found or cannot be read.")

out.release()

print("Video created .")