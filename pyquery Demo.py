import requests

html1 = '''
<div id="container">
    <ul class="list">
        <li class="item-0">first item</li>
        <li class="item-1"><a href="link2.html">second item</a></li>
        <li class="item-0 active"><a href="link3.html"><span class="bold">third item</span></a></li>
        <li class="item-1 active"><a href="link4.html">fourth item</a></li>
        <li class="item-0"><a href="link5.html">fifth item</a></li>
    </ul>
</div>
'''

html = '''
<div class="wrap">
    <div id="container">
        <ul class="list">
            <li class="item-0">first item</li>
            <li class="item-1"><a href="link2.html">second item</a></li>
            <li class="item-0 active"><a href="link3.html"><span class="bold">third item</span></a></li>
            <li class="item-1 active"><a href="link4.html">fourth item</a></li>
            <li class="item-0"><a href="link5.html">fifth item</a></li>
        </ul>
    </div>
</div>
'''

html2 = '''
<div class="wrap">
    Hello,Word
    <p>This is a paragraoh.</p>
    </div>
'''
from pyquery import PyQuery as pq

doc = pq(html)
# print(doc('li'))

# doc = pq(url='https://cuiqingcai.com')
# print(doc('title'))

# doc = pq(requests.get('https://cuiqingcai.com').text)
# print(doc('title'))

# doc = pq(filename='text.html')
# print(doc('li'))

# print(doc('#container .list li'))
# print(type(doc('#container .list li')))

# for item in doc('#container .list li').items():
#    print(item.text())

# items = doc('.list')
# print(type(items))
# print(items)
# lis = items.find('li')
# print(type(lis))
# print(lis)

# lis = items.children()
# print(type(lis))
# print(lis)

# lis = items.children('.active')
# print(lis)

# items = doc('.list')
# container = items.parent() #父节点
# container = items.parents('.wrap') #祖先节点
# print(type(container))
# print(container)

# li = doc('.list .item-0.active')
# print(li.siblings('.active')) #兄弟节点

# li = doc('.item-0.active')
# print(li)
# print(str(li))

# lis = doc('li').items()
# print(type(lis))
# for li in lis:
#    print(li, type(li))

# a = doc('.item-0.active a')
# print(a, type(a))
# print(a.attr('href'))

# a = doc('a')
# print(a, type(a))
# print(a.attr.href)
# for item in a.items():
#    print(item.attr('href'))

# a = doc('.item-0.active a')
# print(a)
# print(a.text())

# li = doc('.item-0.active')
# print(li)
# print(li.html())

# li = doc('li')
# print(li.html())
# print(li.text())
# print(type(li.text()))

# li = doc('.item-0.active')
# print(li)
# li.remove_class('active')
# print(li)
# li.add_class('active')
# print(li)

# li.attr('name', 'link') #方法传参，表示赋值给，无参数表示获取
# print(li)
# li.text('changed item')
# print(li)
# li.html('<span>changed item</span>')
# print(li)

# wrap = doc('.wrap')
# wrap.find('p').remove()
# print(wrap.text())

# 伪类选择器
li = doc('li:first-child')  # 选择 第一个
print(li)
li = doc('li:last-child')  # 最后一个
print(li)
li = doc('li:nth-child(2)')  # 第二个
print(li)
li = doc('li:gt(2)')  # 第三个之后
print(li)
li = doc('li:nth-child(2n)')  # 偶数
print(li)
li = doc('li:contains(second)')  # 包含seond文本的
print(li)
