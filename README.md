# 陈思含 · 个人简历网页

嘉兴大学经济学专业大一学生的个人简历主页，包含教育背景、学习内容、项目经历与三个 Python 爬虫练习项目。

## 在线预览

将本仓库开启 GitHub Pages（Settings → Pages → Source 选择 `main` 分支根目录）后，即可通过 `https://<用户名>.github.io/<仓库名>/` 在线访问。

## 项目结构

```
resume-website/
├── index.html              # 个人简历主页（含项目展示与可展开代码）
├── crawler_baicizhan.py            # 爬虫一：夜曲编程页面 <strong> 标签抓取
├── crawler_360wenku.py             # 爬虫二：360 文库古典诗词页面请求与状态校验
├── crawler_baicizhan_paragraph.py  # 爬虫三：夜曲编程页面前 5 个 <p> 段落提取
└── README.md
```

## 技术栈

- 前端：HTML5 + CSS3（原生，无框架）
- 爬虫：Python、requests、BeautifulSoup4、lxml

## 爬虫项目说明

### 1. 夜曲编程页面信息抓取

使用 `requests.get()` 获取夜曲编程（百词斩）课程页面 HTML，再用 `BeautifulSoup` 解析并提取全部 `<strong>` 标签内容。

### 2. 360 文库古典诗词页面请求与状态校验

构造带检索参数的 URL 发起请求，通过 `response.status_code` 判断响应是否成功；状态码为 200 时截取响应正文前 500 个字符输出。

### 3. 夜曲编程页面前 5 个段落文本提取

使用 `find_all("p")[:5]` 提取页面前 5 个段落标签，遍历读取每个段落的 `string` 文本，并用 `if text_last != None` 过滤空段落，练习标签批量提取、列表切片与空值判断。

> 说明：以上均为学习用途的公开页面请求练习，请遵守目标网站的 robots 协议与相关法律法规，勿用于高频抓取或商业用途。
