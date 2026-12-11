import requests

# 爬虫项目二：请求 360 文库“古典诗词”检索页面，
# 输出 HTTP 状态码，并打印响应正文前 500 个字符，验证页面可正常访问。
url = "https://wenku.so.com/tfd?src=360ss&plan_id=1791035583&group_id=2030037519&keyword=%E5%8F%A4%E5%85%B8%E8%AF%97%E8%AF%8D&aivip_extjson=%7B%22360ocpc%22%3A%7B%22accountid%22%3A%223330293484%22%2C%22keywordid%22%3A%2267914111997%22%2C%22creativeid%22%3A%2211314479658%22%2C%22groupid%22%3A%222030037519%22%2C%22planid%22%3A%221791035583%22%2C%22query%22%3A%22%E5%8F%A4%E5%85%B8%E8%AF%97%E8%AF%8D%22%7D%2C%22pcsem%22%3A%7B%22medium%22%3A%22dianjingps%22%2C%22sputag%22%3A%22sssstttt%22%2C%22aibid%22%3A%22aaaabbbb%22%2C%22retentionstrategy%22%3A%22rrrrssss%22%7D%7D&qhclickid=f31d57ee83084607"
response = requests.get(url)
status = response.status_code
if status == 200:
    content = response.text[:500]
    print(content)
else:
    print("请求未被响应")
