import csv
import json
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

#    with open('movies.txt', 'w', encoding='utf-8'):
#        file.write(f'名称: {name}\n')
#        file.write(f'类别：{categories}\n')
#        file.write(f'上映时间: {published_at}\n')
#        file.write(f'评分: {score}\n')
#        file.write(f'{"=" * 50}\n')
# json
str = '''
[{
    "name": "Bob",
    "gender": "male",
    "birthday": "1992-10-18"
},{
    "name": "Selina",
    "gender": "female",
    "birthday": "1995-10-18"
}]'''
# print(type(str))
# data = json.loads(str)
# rint(data)
# rint(type(data))
# print(data[0]['name'])
# print(data[1].get('name'))

# with open('data.json', encoding='utf-8') as file:
#    str = file.read()
#    data = json.loads(str)
#    print(data)
# data = json.load(open('data.json', encoding='utf-8'))
# print(data)

# data = [{
#    '名字': '王伟',
#    '性别': '男',
#    '出生': '1992-10-18'
# }]
# with open('data.json', 'w', encoding='utf-8') as file:
#    file.write(json.dumps(data, indent=2, ensure_ascii=False))

# json.dump(data, open('data.json', 'w', encoding='utf-8'), indent=2, ensure_ascii=False)

# CSV
with open('E:\data.csv', 'w', newline='', encoding='utf-8-sig') as csvfile:
    writer = csv.writer(csvfile, delimiter=',')
    writer.writerow(['id', 'name', 'age'])
    writer.writerow(['10001', 'Mike', '20'])
    writer.writerow(['10002', 'Bob', '22'])
    writer.writerow(['10003', 'Jordan', '21'])
    writer.writerow(['id', 'name', 'age'])
    writer.writerows([['10001', 'Mike', 20], ['10002', 'Bob', '22'], ['10003', 'Jordan', '21']])
    # 头信息
    fieldnames = ['id', 'name', 'age']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerow({'id': '10001', 'name': 'Mike', 'age': '20'})
    writer.writerow(({'id': '10002', 'name': 'Bob', 'age': '22'}))
    writer.writerow(({'id': '10003', 'name': 'Jordan', 'age': '21'}))
with open('E:\data.csv', 'a', newline='', encoding='utf-8-sig') as csvfile:
    fieldnames = ['id', 'name', 'age']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writerow({'id': '10004', 'name': 'Durant', 'age': '22'})
with open('E:\data.csv', 'a', encoding='utf-8-sig', newline='') as csvfile:
    fieldnames = ['id', 'name', 'age']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writerow({'id': '10005', 'name': '王伟', 'age': '22'})
# 读取
with open('E:\data.csv', 'r', encoding='utf-8-sig') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)
