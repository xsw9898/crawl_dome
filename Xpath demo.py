from lxml import etree

# text = '''
# <div>
#    <ul>
#        <li class = "item-0"><a href="link1.html">first item</a></li>
#        <li class = "item-1"><a href="link2.html">second item</a></li>
#        <li class = "item-inactive"><a href="link3.html">third item</a></li>
#        <li class = "item-1"><a href="link4.html">fourth item</a></li>
#        <li class = "item-0"><a href="link5.html">fifth item</a>
#    </ul>
# </div>
# '''
# html = etree.HTML(text)
html = etree.parse('text.html', etree.HTMLParser())
# result = etree.tostring(html)
# result = html.xpath('//*')
# result = html.xpath('//li')
# result = html.xpath('//li/a')
# result = html.xpath('//ul/a')
# result = html.xpath('//a[@href="link4.html"]/../@class')
# result = html.xpath('//a[@href="link4.html"]/parent::*/@class')
# result = html.xpath('//li[@class="item-0"]')
# result = html.xpath('//li[@class="item-0"]//text()')
result = html.xpath('//li/a/@href')
print(result)
# print(result[0])
# print(result.decode('utf-8'))
