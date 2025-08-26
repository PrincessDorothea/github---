#通过读取txt上的网址，获取图片，同时获取多张图片
import requests
from bs4 import BeautifulSoup as bs
from urllib.parse import urljoin
from pathlib import Path
import mimetypes
from concurrent.futures import ThreadPoolExecutor, as_completed

# 函数1：读取txt上的网址
def read_urls_from_txt(filepath):
    with open(filepath,'r') as f:
        urls = [line.strip() for line in f if line.strip()]
        '''一般的写法：
        for line in f:
            if line.strip():
                urls.append(line.split()) '''
        print(f"从文件{filepath}中读取到{len(urls)}个网址。")
        return urls

# 函数2：获取单个网页上的源码
def fetch_html(url,headers= {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}):
    url = url.strip()
    try:
        rec = requests.get(url,headers=headers,timeout=10)
        if rec.status_code != 200:
            print(f"请求失败，错误代码：{rec.status_code}，网址：{url}")
            return None
        return rec.content # rec.content：是网页的二进制内容（bytes）；
    except requests.RequestException as e:
        print(f"请求异常：跳过{url},错误：{e}")
        return None
    
# 函数3：soup，解析图片url，返还一个url列表
def extract_img_url(html, base_url,seen):
    
    img_urls = []
    soup = bs(html,"html.parser") 
    #用BeautifulSoup把网页源码解析成结构化的HTML树；
    pics = soup.find_all("img")  #获取所有的<img>标签，返回一个列表。
    # 每个元素是一个tag对象，代表一个图片标签
    for i in pics: #遍历所有图片标签
        src = i.get("src") #获取图片标记中的src属性（html中的内容是这样的：<img src="图片的地址" alt="描述文字">
        # src(source)就是图片的url
        if src: #过滤掉None或无效的src
            full_url = urljoin(base_url,src) #urljoin可以聪明的补全缺失部分
            print(f"获取链接：{full_url}")
            if full_url not in seen:
                seen.add(full_url)
                img_urls.append(full_url)
    print(f"提取到{len(img_urls)}个图片链接")
    return img_urls

# 函数4；下载保存图片
def download_image(img_url, save_dir, site_index, img_naming_count, headers= {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}):
    try:
        save = requests.get(img_url, headers=headers, timeout=20)
        if save.status_code == 200:
            content_type = save.headers.get("Content-Type", "")
            ext = mimetypes.guess_extension(content_type.split(";")[0]) or ".jpg"
            img_path = save_dir / f"site{site_index}_image{img_naming_count}{ext}"
            with open(img_path, 'wb') as f: #w表示写入write，b表示binary二进制模式，适用于非文本数据
                f.write(save.content)
            print(f"保存成功：{img_path}，来源：{img_url}")
            return True, img_url
            
        else:
            print(f"无法下载：{img_url}，状态码：{save.status_code}")
            return False
    except requests.RequestException as e:
        print(f"下载失败，错误原因:{e}")
        return False, img_url
    except Exception as e:
        print(f"下载{img_url}时发生未知错误：{e}")
        return False, img_url
       
# 函数5：整合A： 获取一个人的所有作品的图片
def main():
    img_dir = Path("/Users/dorotheasatelier/Pictures/Dorothea_atelier.library/Dorothea_atelier")
    img_dir.mkdir(exist_ok=True)
    seen = set() #set是不重复的集合
    total_downloads = 0
    img_index_for_naming = 0
    urls = read_urls_from_txt("/Users/dorotheasatelier/vscode/python_project/实用代码工具/sites_get.txt")
    
    failed_urls = []
    global_img_counter = 0
    with ThreadPoolExecutor(max_workers=20) as executor:
         # futures列表用于存储所有提交给线程池的任务的Future对象
        # Future对象可以让我们检查任务是否完成，并获取结果
        futures = []
        for index, url in enumerate(urls):
            print(f"\n--- 正在处理页面：{url}(第{index+1}个)---")
            html = fetch_html(url)
            if html == None:
                continue
            img_urls = extract_img_url(html,url,seen)
            if not img_urls:
                print(f"从{url}未发现新的图片链接")
                continue
            
            for img_url in img_urls:
                global_img_counter += 1
                future = executor.submit(download_image, img_url, img_dir, index+1, global_img_counter)
                futures.append(future)
                
        print(f"---所有图片下载任务已提交，等待完成...---")
        # 使用as_completed迭代已完成的任务结果
        # 这比直接对futures列表循环要好，因为它会按任务完成的顺序返回结果，而不是提交的顺序
           
        for future in as_completed(futures):
            success, url = future.result()
            if success:
                total_downloads += 1
            else:
                failed_urls.append(url)
    print(f"\n--- 爬取报告 ---")
    if failed_urls:
        for fail_url in failed_urls:
            print(fail_url)
        print(f"恭喜主人，下载完成！共获取了{total_downloads}张照片！获取失败{len(failed_urls)}个网址！)")
    else:
        print(f"恭喜主人，所有图片均下载成功！共获取了{total_downloads}张照片！")

main()

