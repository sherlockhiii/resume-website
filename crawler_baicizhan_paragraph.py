import requests
from bs4 import BeautifulSoup

# 爬虫项目三：抓取夜曲编程（百词斩）课程页面中前 5 个 <p> 段落文本，
# 遍历每个段落，仅在其文本内容不为空时打印，练习标签提取与空值判断。
url = "https://nocturne-spider.baicizhan.com"
response = requests.get(url)
text_one = response.text
jiexi = BeautifulSoup(text_one, "lxml")
content_all = jiexi.find_all("p")[:5]
for content in content_all:
    text_last = content.string
    if text_last != None:
        print(text_last)
