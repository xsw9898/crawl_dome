# coding : utf-8
import csv
import http.client
import random
import socket
import time
from bs4 import BeautifulSoup

import requests


def get_content(url, data=None):
    header = {
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
        'Accept-Encoding': 'gzip, deflate',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Connection': 'keep-alive',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.127 Safari/537.36'
    }
    timeout = random.choice(range(80, 180))
    while True:
        try:
            rep = requests.get(url, headers=header, timeout=timeout)
            rep.encoding = 'utf-8'
            # req = urllib,request.Request(url, data, header)
            # response = urllib.request.urlopen(req, timeout=timeout)
            # html1 = response.read().decode('UTF-8', errors='ignore')
            # response.close()
            break
        # except urllib.request.HTTPError as e:
        #        print( '1:1, e)
        #        time.sleep(random.choice(range(5, 10)))
        #
        # except urllib.request.URLError as e:
        #   print( '2:', e)
        #   time,sleep(random.choice(range(5,10)))
        except socket.timeout as e:
            print('3:', e)
            time.sleep(random.choice(range(8, 15)))

        except socket.timeout as e:
            print('4:', e)
            time.sleep(random.choice(range(20, 60)))

        except http.client.BadStatusLine as e:
            print('5:', e)
            time.sleep(random.choice(range(30, 80)))

        except http.client.IncompleteRead as e:
            print('6:', e)
            time.sleep(random.choice(range(5, 15)))

    return rep.text
    # return html_text


def get_data(html_text):
    final = []
    bs = BeautifulSoup(html_text, "html.parser")  # 创建BeautifulSoup对象
    body = bs.body  # 获取body部分
    data = body.find('div', attrs={'id': '7d'})
    # data = body.find('div', {'id': '7d'})  # 找到id为7D的div
    ul = data.find('ul')  # h获取ul部分
    li = ul.find_all('li')  # 获取所有的li

    for day in li:  # 对每个li标签中的内容进行遍历
        temp = []
        date = day.find('h1').string  # 找到日期
        temp.append(date)  # 添加到temp中
        inf = day.find_all('p')  # 找到Li中的所有P标记
        temp.append(inf[0].string, )  # 第一个P标签中的内容（天气情况）加到 temp 中
        if inf[1].find('span') is None:
            temperature_highest = None  # 天气预兆可能没有当天的最高气温（到了晚上，就是这样），需要加个判断语句，来输出最低气温
        else:
            temperature_highest = inf[1].find('span').string  # 找到最高气温
            temperature_highest = temperature_highest.replace('℃', '')  # 到了晚上网站会便，最高温度后面也有个℃
        temperature_lowest = inf[1].find('i').string  # 找到最低气温
        temperature_lowest = temperature_lowest.replace('℃', '')  # 最低温度后面有个℃，去掉这个符号
        temp.append(temperature_highest)  # 最搞温度添加到temp中
        temp.append(temperature_lowest)  # 最低温度添加到temp中
        final.append(temp)  # 将temp加到final中

    return final


def write_data(data, name):
    file_name = name
    with open(file_name, 'a+', errors='ignore', newline='') as f:
        f_cvs = csv.writer(f)
        f_cvs.writerows(data)


if __name__ == '__main__':
    url = 'http://www.weather.com.cn/weather/101190401.shtml'
    html = get_content(url)
    result = get_data(html)
    write_data(result, 'E:\weather.csv')
