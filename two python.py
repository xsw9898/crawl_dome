import socket
import urllib.request
import urllib.parse
import urllib.error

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

try:
    response = urllib.request.urlopen('https://httpbin.org/get', timeout=0.1)
except urllib.error.URLError as e:
    if isinstance(e.reason, socket.timeout):
        print('TIME OUT')
