import requests

from lxml import etree

from docx import Document

if _name_ == '_main_':
    headers = {'User-Agent': 'Mozilla/5.0 (windows NT 11.0; win64; x86) '
                             'Applewebkit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.97 Safari/537.36'}

    url = 'http://www.manongjc.com/detail/7-tyzzyvdyjzszbif.html'

    rs = requests.get(url=url, headers=headers)

    root = etree.HTML(rs.content)

    texts = root.xpath('//div[@class="article-content"]/p/text()')

    document = Document()

    f = open('javaWeb.txt', 'w', encoding='utf-8')
    for text in texts:

        str(text).replace('\xa0\xa0\xa0', '')

        document.add_paragraph(text)

        print(text)

        document.save('javaweb.docx')

