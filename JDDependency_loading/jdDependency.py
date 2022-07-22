# 获取赖加载数据参数
import math
import re
import time

from lxml import html

import requests


def get_params(html_data):
    # html_data：网页的源码，从里面提取出数据
    html1 = html.etree.HTML(html_data)
    init_script = html1.xpath('//script/text()')[5]
    param_script = html1.xpath('//script/text()')[2]
    params = re.findall('.*log_id:\'(.*?)\',.*SEARCH.base_url="(.*)";.*', param_script,
                        re.DOTALL)  # re.DOTALL表示.能匹配包括\n在内的字符

    init_params = re.findall(r'.*s.init\((.*?)\);.*', init_script, re.DOTALL)
    init_params = str(init_params[0]).split(',')
    # 获取SEACH.init里的参数值
    for i in range(len(init_params)):
        if init_params[i].replace('"', '').isdecimal():
            init_params[i] = int(init_params[i].replace('"', ''))
        else:
            init_params[i] = init_params[i].replace('"', '')
    base_url = str(params[0][1])  # 获取this.base_url参数值
    strinfo = re.compile('x26')
    base_url = strinfo.sub('&', base_url)
    strinfo = base_url.replace("\\", '')
    print(strinfo)
    param = []
    param.append(init_params)
    param.append(strinfo)
    return param


def scroll(init_param, html_data, base_url):
    # init_param：SEARCH.init函數裏的參數值，上面哪個函數已經實現了
    # html_data：網頁的源碼，從裏面提取出數據
    # base_url：SEARCH.base_url，上面函數已經實現了
    html1 = html.etree.HTML(html_data)
    page = init_param[0] + 1
    base = 's_new.php?'
    container_obj = html1.xpath('//*[@id="J_goodsList"]')[0]
    if (page == 1):
        start = 1
    else:
        if int(init_param[6]) > 0:
            start = (page - 1) * 30 - init_param[6] + 1 + init_param[8]
        else:
            start = (page - 1) * 30 + 1

    # B = "s_new.php?" + base_url + "&page=" + str(page) + "&s=" + str(start) + "&click=" + str(click)
    url = base + base_url + '&page=' + str(page) + '&s=' + str(start) + '&scrolling=y&log_id=' + str(time.time())[
                                                                                                 0:-2] + '&tpl='
    c = "_L" if container_obj.xpath('*[@class="gl-type-2"]') else "_M"
    C = container_obj.xpath('//ul[contains(@class,"gl-warp")]/@data-tpl')[0] + c if \
    container_obj.xpath('//ul[contains(@class,"gl-warp")]/@data-tpl')[0] else "3_M"
    B = url + C
    if page % 2 == 0:
        G = "data-pid" if C.find('3_') == 0 else "data-sku"
        show = container_obj.xpath(f'//ul[contains(@class,"gl-warp")]/li[@' + G + ']')
        if show == []:
            B = B + "&show_items=" + ','.join(
                container_obj.xpath('//ul[contains(@class,"gl-warp")]/li[@' + G + ']'))
        else:
            B = B + "&show_items=" + ','.join(
                container_obj.xpath('//ul[contains(@class,"gl-warp")]/li[@' + G + ']/@' + G))
    return B


def page(G, init_param, base_url):
    # G：是page_count，主要是頁碼，根據規律是翻頁為單數(1,3,5,7...)，也就是第一頁為1，第二頁為3以此類推，雙數是獲取賴加載的(跟這裏面沒關系，是上面哪個代碼的)
    # init_param：SEARCH.init函數裏的參數值，上面哪個函數已經實現了
    # base_url：SEARCH.base_url，上面函數已經實現了
    G = 1 if int(G) < 1 else int(G)
    # C = 1 if init_param[4] else 2
    # E = 30 * C
    # H = 4 * C
    # B = 2 * C
    # current_page = init_param[0]
    # next_start = init_param[6]
    # prev_start = init_param[7]
    advware_count = init_param[6]
    repeat_count = init_param[8]
    # promotion_count = init_param[9]
    # start = 1

    if G == 1:
        start = 1
    else:
        if int(advware_count) > 0:
            start = (G - 1) * 30 - int(advware_count) + 1 + int(advware_count)
        else:
            start = (G - 1) * 30 + 1

    return "Search?" + base_url + "&page=" + str(G) + "&s=" + str(start) + "&click=0"

    # I = 0
    # if G == 1:
    #     I = 1
    # else:
    #     if G < current_page:
    #         I = prev_start - (current_page - G) * E + min(advware_count, (current_page - 1) * H) - min(advware_count, (G - 1) * H) + min(promotion_count, (current_page - 1) * B) - min(promotion_count, (G - 1) * B)
    #     else:
    #         if G == current_page:
    #             I = prev_start
    #         else:
    #             I = next_start + (G - current_page - 1) * E - min(advware_count, (G - 1) * H) + min(advware_count, current_page * H) - min(promotion_count, (G - 1) * B) + min(promotion_count,current_page * B)
    # return "Search?" + base_url + "&page=" + str(G) + "&s=" + str(I) + "&click=0"


if __name__ == "__main__":
    headers = {
        'authority': 'search.jd.com',
        'method': 'GET',
        'scheme': 'https',
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
        'accept-encoding': 'gzip, deflate, br',
        'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'cache-control': 'max-age=0',
        'cookie': '__jdv=122270672|direct|-|none|-|1657681775183; __jdu=1657681775180533060872; areaId=1; shshshfpa=6e563273-3367-0574-4a33-dfd7055afa0c-1657681939; shshshfpb=duUaRvVHrAjSFNdkxFXdV8A; rkv=1.0; qrsc=3; PCSYCityID=CN_110000_110100_0; ipLoc-djd=1-2802-54745-0; __jdc=122270672; ip_cityCode=2802; __jda=122270672.1657681775180533060872.1657681775.1657712438.1657723898.8; __jdb=122270672.1.1657681775180533060872|8.1657723898; shshshfp=e9a53d2b76ee1d794d062c7e33cae348; shshshsID=42248d6a93dc5f6aadb15b0c69a0b3cf_1_1657723898412; 3AB9D23F7A4B3C9B=FPQX76SW2RFHV7ZGK3TRCVDS4ZVZUV6V3VCQJ52G6SHZJKFTKYV6GJILOGUV4VB7G5QO42THSIDFZWMWODNOBKV64Y',
        'sec-ch-ua-mobile': '?0',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/103.0.0.0 Safari/537.36'

    }

    response = requests.get('https://search.jd.com/Search?keyword=手机&enc=utf-8', headers=headers)
    html_data = response.text
    init_param, base_url = get_params(response.text)
    print(scroll(init_param, html_data, base_url))
    # print(get_params(response.text))
