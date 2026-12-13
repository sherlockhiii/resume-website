import requests
from bs4 import BeautifulSoup
import jieba 
from collections import Counter
url="https://movie.douban.com/review/best/"
headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36 Edg/159.0.0.0"}
response=requests.get(url,headers=headers)
html=response.text
jiexi=BeautifulSoup(html,"lxml")
content_fj=jiexi.find_all(class_="short-content")
a=[]
for i in content_fj:
    content_new=i.text
    content_jje=jieba.lcut(content_new)
    for b in content_jje:
        if b!=" " and b!="，" and b!="。" and b!="\n":
            a.append(b)
count_all=Counter(a)
top_word=count_all.most_common(10)
print(top_word)