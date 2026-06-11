import os, subprocess

# 读取文件中的数字并增加1
with open("N", 'r') as file:n = int(file.read())

# 写入增加后的数字到文件
with open("N", 'w') as file:file.write(str(n+1))

# 图片文件夹路径
input_folder = 'H/'
# 输出视频文件的路径
output_video = f'{n}.avi'

# 读取图片并创建视频的参数
frame_rate = 2  # 每秒帧数
width = 640  # 视频宽度
height = 480  # 视频高度

# 构造 ffmpeg 命令
ffmpeg_cmd = [
    'ffmpeg',
    '-y',  # 覆盖输出文件，如果存在的话
    '-r', str(frame_rate),  # 设置帧率
    '-s', f'{width}x{height}',  # 设置视频尺寸
    '-i', f'{input_folder}%02d.png',  # 输入文件模板
    output_video  # 输出文件
]

# 运行 ffmpeg 命令
subprocess.run(ffmpeg_cmd, check=True)
