from moviepy.editor import AudioFileClip, VideoFileClip
import requests

# 假设audio_url和video_url是音频和视频的URL
audio_url = '你的音频URL'
video_url = '你的视频URL'
file_name = '你的文件名'

def send_request(url):
    response = requests.get(url)
    return response

print('正在请求音频数据')
audio_data = send_request(audio_url).content
print('正在请求视频数据')
video_data = send_request(video_url).content

with open(file_name + '.mp3', mode='wb') as f:
    f.write(audio_data)
print('正在保存音频数据')

with open(file_name + '.mp4', mode='wb') as f:
    f.write(video_data)
print('正在保存视频数据')

def merge_data(video_name):
    print('视频合成开始:', video_name)
    audioclip = AudioFileClip(video_name + '.mp3')
    videoclip = VideoFileClip(video_name + '.mp4')
    
    # 3. 获取视频和音频的时长
    video_time = videoclip.duration
    audio_time = audioclip.duration
    
    # 4. 对视频或者音频进行裁剪
    if video_time > audio_time:
        # 视频时长 > 音频时长，对视频进行截取
        videoclip_new = videoclip.subclip(0, audio_time)
        audioclip_new = audioclip  # 这里不需要创建新的音频片段
    else:
        # 视频时长 <= 音频时长，对音频进行裁剪
        audioclip_new = audioclip.subclip(0, video_time)
        videoclip_new = videoclip  # 这里不需要创建新的视频片段
    
    # 5. 合并视频和音频
    final_clip = videoclip_new.set_audio(audioclip_new)
    
    # 6. 导出最终视频
    final_clip.write_videofile(video_name + '_final.mp4', codec='libx264', audio_codec='aac')

# 调用函数进行视频合成
merge_data(file_name)
