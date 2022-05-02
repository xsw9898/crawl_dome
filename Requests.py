import re

import requests

# r = requests.get('https://www.baidu.com/')

# print(type(r))
# print(r.status_code)
# print(type(r.text))
# print(r.text[:100])
# print(r.cookies)

# r = requests.get('https://www.httpbin.org/get')
# print(r.text)

# data = {
#    'name': 'germey',
#    'age': '25'
# }

# r = requests.get('https://www.httpbin.org/get', params=data)
# print(r.text)

# r = requests.get('https://www.httpbin.org/get')
# print(type(r.text))
# print(r.json())
# print(type(r.json()))

# r = requests.get('http://ssr1.scrape.center/')
# pattern = re.compile('<h2.*?>(.*?)</h2>', re.S)
# titles = re.findall(pattern, r.text)
# print(titles)

# 抓取二进制数据

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.127 Safari/537.36'
}
r = requests.get('https://scrape.center/favicon.ico')
with open('favicon.ico', 'wb') as f:
    f.write(r.content)
print(r.text)
print(r.content)
