import requests

from lxml import etree



headers = {'User-Agent': 'Mozilla/5.0 (windows NT 11.0; win64; x86) '
                         'Applewebkit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.97 Safari/537.36'}

url = 'http://www.manongjc.com/detail/7-tyzzyvdyjzszbif.html'

rs = requests.get(url=url, headers=headers)

root = etree.HTML(rs.content)

texts = root.xpath('//div[@class="article-content"]/p/text()')


