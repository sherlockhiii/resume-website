import requests
from bs4 import BeautifulSoup

# 爬虫项目一：抓取夜曲编程（百词斩）课程页面中的重点标签
url = "https://nocturne-spider.baicizhan.com"
response = requests.get(url)
html = response.text
soup = BeautifulSoup(html, "lxml")
find_marrige = soup.find_all("strong")
print(find_marrige)
