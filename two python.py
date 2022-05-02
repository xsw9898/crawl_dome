import http.cookiejar
import socket
import urllib.request
import urllib.parse
import urllib.error
from urllib import request, parse
from urllib import request, error
from urllib.request import HTTPPasswordMgrWithDefaultRealm, HTTPBasicAuthHandler, build_opener
from urllib.request import ProxyHandler, build_opener
from urllib.error import URLError

# response = urllib.request.urlopen('https://www.python.org')

# data = bytes(urllib.parse.urlencode({'name': 'germey'}), encoding = 'utf-8')
# response = urllib.request.urlopen('https://www.httpbin.org/post', data = data)
# print(response.read().decode('utf-8'))

# print(response.read().decode('utf-8'))

# print(type(response))

# print(response.status)

# print(response.getheaders())

# print(response.getheader('Server'))

# response = urllib.request.urlopen('https://httpbin.org/get', timeout=0.1)
# print(response.read())
import requests

# try:
#    response = urllib.request.urlopen('https://httpbin.org/get', timeout=0.1)
# except urllib.error.URLError as e:
#    if isinstance(e.reason, socket.timeout):
#        print('TIME OUT')


# url = 'https://www.httpbin.org/post'
# headers = {
#    'User-Agent': 'Mozilla/4.0 (compatible; MSIE 5.5; Windows NT)',
#    'host': 'www.httpbin.org'
# }
# dict = {'name': 'germey'}
# data = bytes(parse.urlencode(dict), encoding = 'utf-8')
# req = request.Request(url=url, data=data, headers = headers ,method= 'POST')
# response = request.urlopen(req)
# print(response.read().decode('utf-8'))


# 验证
# username = 'admin'
# password = 'admin'
# url = 'https://ssr3.scrape.center/'

# p = HTTPPasswordMgrWithDefaultRealm()
# p.add_password(None, url, username, password)
# auth_handler = HTTPBasicAuthHandler(p)
# opener = build_opener(auth_handler)

# try:
#    result =  opener.open(url)
#    html = result.read().decode('utf-8')
#    print(html)
# except urllib.URLError as e:
#    print(e.reason)


# 代理
# proxy_handler = ProxyHandler({
#    'http': '127.0.0.1:8080',
#    'https': '127.0.0.1:8080'
# })
# opener = build_opener(proxy_handler)
# try:
#    response = opener.open('https://www.baidu.com')
#    print(response.read().decode('utf-8'))
# except URLError as e:
#    print(e.reason)


# Cookie
# cookie = http.cookiejar.CookieJar()
# handler = urllib.request.HTTPCookieProcessor(cookie)
# opener = urllib.request.build_opener(handler)
# response = opener.open('https://www.baidu.com')
# for item in cookie:
#    print(item.name + '=' + item.value)

# filename = 'cookie.txt'
# cookie = http.cookiejar.MozillaCookieJar(filename)
# cookie = http.cookiejar.LWPCookieJar(filename)
# handler = urllib.request.HTTPCookieProcessor(cookie)
# opener = urllib.request.build_opener(handler)
# response = opener.open('https://www.baidu.com')
# cookie.save(ignore_discard=True, ignore_expires=True)

# cookie = http.cookiejar.LWPCookieJar()
# cookie.load('cookie.txt', ignore_expires=True, ignore_discard=True)
# handler = urllib.request.HTTPCookieProcessor(cookie)
# opener = urllib.request.build_opener(handler)
# response = opener.open('https://www.baidu.com')
# print(response.read().decode('utf-8'))

# URLError
# try:
#    response = request.urlopen('https://cuiqiangcai.com/404')
# except error.URLError as e:
#    print(e.reason)
# except error.HTTPError as e:
#    print(e.reason, e.code, e.headers, sep='\n')

# try:
#    response = request.urlopen('https://cuiqiangcai.com/404')
# except error.HTTPError as e:
#    print(e.reason, e.code. e.headers, sep='\n')
# except error.URLError as e:
#    print(e.reason)
# else:
#    print('Request Successfully')

# try:
#    response = urllib.request.urlopen('https://www.baidu.com', timeout=0.01)
# except urllib.error.URLError as e:
#    print(type(e.reason))
#    if isinstance(e.reason, socket.timeout):
#        print('TIME OUT')
