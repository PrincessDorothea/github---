import subprocess
# 执行yt-dlp来下载YouTube视频
'''
需要输入的命令：
/Applications/yt-dlp_macos --cookies-from-browser edge -f best "https://www.youtube.com/watch?v=ORz78nrqXvw"
'''
# --recode-video mp4 储存为mp4
# --cookies-from-browser 使用cookies
# 可选项 详见 https://github.com/yt-dlp/yt-dlp
url = input("请输入网址： ")
# command = "/Applications/yt-dlp_macos --cookies-from-browser edge  --recode-video mp4 " +url
command = "/Applications/yt-dlp_macos --cookies-from-browser safari -f 'bestvideo+bestaudio/best' --merge-output-format mp4 " + url
print(f"将要下载{url}，请稍后...")

try:
    subprocess.run(command, shell=True, check=True)
    print("\n下载成功！")
except Exception as e:
    print(f"下载失败，错误如下：\n {e}")