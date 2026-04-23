import whisper
import ffmpeg
import os

# 1. 语音识别生成字幕
print("正在识别语音并生成字幕...")
model = whisper.load_model("base")
result = model.transcribe("raw_video.mp4", language="zh")

# 生成 SRT 格式字幕
with open("subtitles.srt", "w", encoding="utf-8") as f:
    for i, segment in enumerate(result["segments"]):
        start_time = segment["start"]
        end_time = segment["end"]
        text = segment["text"].strip()
        
        # 格式化时间戳 HH:MM:SS,mmm
        def format_time(seconds):
            h = int(seconds // 3600)
            m = int((seconds % 3600) // 60)
            s = int(seconds % 60)
            ms = int((seconds % 1) * 1000)
            return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
            
        f.write(f"{i+1}\n")
        f.write(f"{format_time(start_time)} --> {format_time(end_time)}\n")
        f.write(f"{text}\n\n")

print("字幕文件 subtitles.srt 已生成。")

# 2. 剪辑与合成 (示例：去除前3秒和后5秒，并烧录字幕)
print("正在进行视频剪辑与字幕合成...")
try:
    # 获取原视频时长
    probe = ffmpeg.probe("raw_video.mp4")
    duration = float(probe['format']['duration'])
    
    # 设定裁剪时间（根据实际录音情况调整）
    trim_start = 3
    trim_end = 5
    new_duration = duration - trim_start - trim_end
    
    if new_duration > 0:
        stream = ffmpeg.input("raw_video.mp4", ss=trim_start, t=new_duration)
        # 烧录字幕，设置样式：字体大小、颜色、位置
        # 注意：ffmpeg-python 的 filter 参数传递方式
        stream = ffmpeg.filter(stream, 'subtitles', filename='subtitles.srt', force_style="FontName='Heiti SC',FontSize=24,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=3,Outline=2,Shadow=1,Alignment=2,MarginV=30")
        output_stream = ffmpeg.output(stream, "final_video.mp4", vcodec='libx264', acodec='aac')
        ffmpeg.run(output_stream, overwrite_output=True)
        print("处理完成！最终视频已保存为 final_video.mp4")
    else:
        print("视频时长不足以进行设定的裁剪。")
except Exception as e:
    print(f"处理过程中出错: {e}")
    # 如果剪辑失败，至少保留带字幕的版本
    stream = ffmpeg.input("raw_video.mp4")
    stream = ffmpeg.filter(stream, 'subtitles', filename='subtitles.srt', force_style="FontName='Heiti SC',FontSize=24,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=3,Outline=2,Shadow=1,Alignment=2,MarginV=30")
    output_stream = ffmpeg.output(stream, "final_video_subbed.mp4", vcodec='libx264', acodec='aac')
    ffmpeg.run(output_stream, overwrite_output=True)
    print("已生成带字幕版本 final_video_subbed.mp4")
