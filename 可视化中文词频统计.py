import jieba  # 导入我们的小助手 jieba
import re     # 导入正则表达式库，用来去掉标点符号
from collections import Counter # 导入计数器工具，让统计更方便
import plotly.express as  px
import pandas as pd #专门处理表格数据的

# 1. 定义一个函数来处理小说文本
def count_word_frequency():
    """
    读取小说文件，进行中文分词，并统计词频。
    Returns:
        list: 一个包含 (词语, 频率) 元组的列表，按频率降序排列。
              或者在文件读取失败时返回 None。
    """
    file_path = input("请输入文件名: ")
    print(f"正在努力读取文件：{file_path}")
    try:
     with open(file_path, 'r', encoding='utf-8',errors='ignore') as f:
            text = f.read()
            print("文件读取成功！开始处理文本...")
    except FileNotFoundError:
        print(f"哎呀，找不到这个文件：{file_path}。")
        return None
    except Exception as e:
        print(f"读取文件时发生了其他错误：{e}")
        return None

    # 2. 清理文本：去掉标点符号和特殊字符，让分词更准确
    # 我们用正则表达式把不是中文、字母、数字的字符都替换成空格
    text = re.sub(r'[^\u4e00-\u9fa5a-zA-Z0-9]', ' ', text)
    # 把连续的多个空格合并成一个
    text = re.sub(r'\s+', ' ', text).strip()
    print("文本清理完成，准备分词...")

    # 3. 中文分词
    # jieba.cut 会返回一个生成器，我们把它转换成一个列表
    # cut_all=False 表示使用精确模式分词
    words = list(jieba.cut(text, cut_all=False))
    print(f"分词完成！总共得到了 {len(words)} 个词语（包含单字和停用词）。")

    # (可选) 移除停用词：比如“的”、“了”、“是”这些常见但意义不大的词
    # 可以自己定义一个停用词列表，或者从网上找一个
    stopwords = {'的', '只是', '然后', '可以', '着', '啊', '呀', '啦', '吧', '呢', '吗', '嘛', '噢', '哈',
    '我们', '你们', '他们', '她们', '它们', '一样', '一边', '这么',
    '这里', '那里', '怎么', '如此', '这个', '忽然', '一下',
     '但是', '可是', '然而', '因此', '所以',
    '虽然', '尽管', '如果', '那么', '并且', '而且', '或者', '以及', '除非',
    '否则', '不过', '此外', '如同', '犹如',
     '关于', '经过', '通过', '凭借', '按照', '根据',
     '十分', '非常', '尤其', '正在', '马上', '立即',
    '渐渐', '往往', '常常', '总是', '始终', '终于', '才', '就', '都',
    '也', '还', '只有', '只要', '可能', '能够', '知道', '觉得', '认为',
    '看见', '起来', '下去', '出来', '进来', '过去', '过来', '回去', '回来',
    '上去', '上来', '下去', '下来', '出去',
    '一种', '一些', '若干',  '全部', '所有', '任何',
    '那个', '这些', '那些',
                 '自己','已经', '因为', '说道', '没有', '什么', '了', '不是', '我', '你', '他', '她', '它', '们', '这', '那', '一个', ' ', '\n', '\t'} 
    meaningful_words = [word for word in words if word not in stopwords and len(word) > 1] # 同时去掉单字词
    print(f"移除了停用词和单字词后，剩下 {len(meaningful_words)} 个有意义的词语。")

    # 4. 统计词频
    # 使用 Counter 可以非常方便地统计列表中元素的出现次数
    word_counts = Counter(meaningful_words)
    print("词频统计完成！")

    # 5. 获取最常见的词语
    # most_common(N) 可以直接获取频率最高的 N 个词和它们的频率
    # 我们这里获取前 50 个吧
    top_words = word_counts.most_common(50)

    return top_words

words_data = count_word_frequency()
if words_data:
    df = pd.DataFrame(words_data, columns=["词语", "词频"])
    print("转化成dataframe成功！预览如下：")
    print(df.head())
fig = px.bar(df, x='词语', y='词频', title="小说词频统计TOP50",
             color='词频', text='词频')
fig.show()

words, counts = [], []
def visualize_count():
    # title = "词频统计"
    labers = {'x':"词语", 'y':"词频"}
    #fig = px.bar(x=)

'''    if __name__ == "__main__":
        novel_file = "/Users/dorotheasatelier/vscode/python_project/我的爆乳巨臀专用肉便器.txt"   
        # 调用我们写的函数
        top_frequency = count_word_frequency()
        # 6. 结果展示
        if top_frequency:
            print("\n--- 词频统计结果 (Top 50) ---")
            for word, frequency in top_frequency:
                print(f"词语：{word:<10} 出现次数：{frequency}")
            
        else:
            print("处理失败了，检查一下前面的错误信息吧。") '''

