import re

from pyquery import PyQuery as pq
import requests

url = 'https://ssr1.scrape.center/'
html = requests.get(url).text
doc = pq(html)
items = doc('.el-card').items()

file = open('E:\movies.txt', 'w', encoding='utf-8')
for item in items:
    # 名称
    name = item.find('a > h2').text()

    # 类别
    categories = [item.text() for item in item.find('.categories button span').items()]

    # 上映时间
    published_at = item.find('.info:contains(上映)').text()
    published_at = re.search('(\d{4}-\d{2}-\d{2})', published_at).group(1) \
        if published_at and re.search('(\d{4}-\d{2}-\d{2})', published_at) else None

    # 评分
    score = item.find('p.score').text()

    with open('movies.txt', 'w', encoding='utf-8'):
        file.write(f'名称: {name}\n')
        file.write(f'类别：{categories}\n')
        file.write(f'上映时间: {published_at}\n')
        file.write(f'评分: {score}\n')
        file.write(f'{"=" * 50}\n')
