import logging
import re
from requests.auth import HTTPBasicAuth
from requests_oauthlib import OAuth1
import requests
from requests import Request, Session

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

# headers = {
#    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.127 Safari/537.36'
# }
# r = requests.get('https://scrape.center/favicon.ico')
# with open('favicon.ico', 'wb') as f:
#    f.write(r.content)
# print(r.text)
# print(r.content)

# data = {'name': 'germey', 'age': '25'}
# r = requests.post('https://www.httpbin.org/post', data=data)
# print(r.text)

# r = requests.get('https://ssr1.scrape.center/')
# print(type(r.status_code), r.status_code)
# print(type(r.headers), r.headers)
# print(type(r.cookies), r.cookies)
# print(type(r.url), r.url)
# print(type(r.history), r.history)

# files = {'files': open('favicon.ico', 'rb')}
# r = requests.post('https://www.httpbin.org/post', files=files)
# print(r.text)

# r = requests.get('https://www.baidu.com')
# print(r.cookies)
# for key, value in r.cookies.items():
#    print(key + '=' + value)

# headers = {
#    'Cookie': 'tz=Asia/Shanghai; tz=Asia/Shanghai; _octo=GH1.1.349065520.1638708093; _device_id=1487f1a829b9939b8bddcd895981034e; has_recent_activity=1; user_session=pn8oTjF1CMmBTezJ9rDOZYYzHQx8l7fDV2eV4BMDaUtaIMdK; __Host-user_session_same_site=pn8oTjF1CMmBTezJ9rDOZYYzHQx8l7fDV2eV4BMDaUtaIMdK; color_mode={"color_mode":"auto","light_theme":{"name":"light","color_mode":"light"},"dark_theme":{"name":"dark","color_mode":"dark"}}; logged_in=yes; dotcom_user=xsw9898; _gh_sess=ioI1tT08+2YIy3pqrJIlNLzjCmucL4iyPx4m634Naoa2YsmwyiM0ZKNL2kFQECMV18ZhFhilh77cdPyyaWrblM/HG2L3r9cS3vjUNohTUgDxyBw03m30PJ0y+Vz4S2rUTFEeBLhn73JGkzeGNbgQP7tPcz3LIksjhHCedCwCv3vxhUMO41EsO4tYcUo5fZXoyeLiTcb3JdJ+VVkzcXaIldWOevXMw8RfXh/WTMsyxC/EHgAHzC7Og0HPbsa4hcjK2LlAqJgmwyD7pryrsUjA1JrDNm8jS4xcpcp6Gh5t5o+zo8lgPlBR87TtuOUJcAwQ3/XW1rHUQw2tdRRvhIDLshncpjorYDQrg5fHCrYjv0lVB3XaM7s2V/6M807L+boX/e7TvMf6YACLgbqBWKC5Ta+xQH09VHkc68tWv0kj0hXLtRUQiNmHD1MwauoMrjAdIN2WIg==--YT3hXK0CzbgDckFU--AhIUb2oftNRimUxH5FG8Pw==',
#    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.127 Safari/537.36'
# }
# r = requests.get('https://github.com/', headers=headers)
# print(r.text)

# cookies = 'tz=Asia/Shanghai; tz=Asia/Shanghai; _octo=GH1.1.349065520.1638708093; _device_id=1487f1a829b9939b8bddcd895981034e; has_recent_activity=1; user_session=pn8oTjF1CMmBTezJ9rDOZYYzHQx8l7fDV2eV4BMDaUtaIMdK; __Host-user_session_same_site=pn8oTjF1CMmBTezJ9rDOZYYzHQx8l7fDV2eV4BMDaUtaIMdK; color_mode={"color_mode":"auto","light_theme":{"name":"light","color_mode":"light"},"dark_theme":{"name":"dark","color_mode":"dark"}}; logged_in=yes; dotcom_user=xsw9898; _gh_sess=EIAShNlzYoSf7OZLybAec5cqk/1eHwcgKLkc1M9viw9atOBEjTTPY+M1pv5YtrEK8kBIzSihUykgwzjSXPolxuDrDHTcNuM9DGwAeAretLQu9Dee1MEfK5jw/Sv8CQrIYeQKWeu5cG8wj4Wi+k6OwcVWZVcXnR/hn7F9RlxpBPDlB1Qv1eMwBjYUt6p15c4NUCJQdyN4DL67Wr38zBU5aPq8rWfkYD52GcjJK5+WJxvz7J0fF8p5Crbo8bhSDJAmr2grGhsePPRzD5DJIZZTJctPItsUMWb947LIm2qSsajAPL/hvKhaU5KXm/vKCFTeApODapux9pU9/ZwWOPnJbp9YeHVzIrPEKk96EEXnV2CY/G7Mww2kC6WsviMHzeQl/kXe0fP7qz+vFGDXf7DIsMxrjzvsZXigPNNCouKhfTYdXr4Jf6WSzDBq0dOPgXfbnn91cw==--f3LeD8/Edxe/S0bf--IqmFvKZxt4GlAfhcf/LluQ=='
# jar = requests.cookies.RequestsCookieJar()
# headers = {
#    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.127 Safari/537.36'
# }
# for cookies in cookies.split(';'):
#    key, value = cookies.split('=', 1)
#    jar.set(key, value)
# r = requests.get('https://github.com/', cookies=jar, headers=headers)
# print(r.text)

# requests.get('https://httpbin.org/cookies/set/number/123456789')
# r = requests.get('https://www.httpbin.org/cookies')
# print(r.text)

# s = requests.Session()
# s.get('https://www.httpbin.org/cookies/set/number/123456789')
# r = s.get('https://www.httpbin.org/cookies')
# print(r.text)
import urllib3

# urllib3.disable_warnings()
# logging.captureWarnings(True)
# response = requests.get('https://ssr2.scrape.center/', verify=False)
# response = requests.get('https://ssr2.scrape.center/', cert=('/path/server.crt', '/path/server.key'))
# print(response.status_code)

# 超时设置
# r = requests.get('https://httpbin.org/get', timeout=(5, 30))
# print(r.status_code)


# r = requests.get('https://ssr3.scrape.center/', auth=HTTPBasicAuth('admin', 'admin'))
# print(r.status_code)


# url = 'https://api.twitter.com/1.1/account/verify_credentials.json'
# auth = OAuth1('YOU_APP_KEY', 'YOU_APP_SECRET', 'USER_OAUTH_TOKEN', 'USER_OAUTH_TOKEN_SECRET')
# requests.get(url, auth=auth)

url = 'https://www.httpbin.org/post'
data = {'name': 'germey'}
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.127 Safari/537.36'
}
s = Session()
req = Request('POST', url, data=data, headers=headers)
prepped = s.prepare_request(req)
r = s.send(prepped)
print(r.text)
