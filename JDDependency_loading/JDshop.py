import requests, json, re, time
from lxml import html


# 獲取商品url鏈接
def get_url(url, page):
    url = url + "&page=" + str(page) + "&sort=sort_rank_asc&trans=1&JL=6_0_0#J_main"
    headers = {

        'authority': 'list.jd.com',
        'method': 'GET',
        'path': '/' + url.split('/')[-1],
        'scheme': 'https',
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3',
        'accept-encoding': 'gzip, deflate, br',
        'accept-language': 'zh-CN,zh;q=0.9',
        'cache-control': 'max-age=0',
        'cookie': 'shshshfpa=5c6cc71b-f7c9-c599-4cf2-b2c77ee0ff76-1568857061; __jdu=1342884474; shshshfpb=z7w%20Zoy0K6j7B5LKkhdAtYw%3D%3D; pinId=rRxdLVRyxcB4XFEJGa59I7V9-x-f3wj7; TrackID=1liVQSk1qNZWq_Ga8sbgqj-cYmyMpu5UDkT_Ygy0C5PgOITxNMb2QT0kd0tJGMUuCHDOoL1cHAxkNW5WKWj9vqX7huGlNhOFUXy737p4NXeUIvIzbXXY-qTBCqmq7VwKv; areaId=1; ipLoc-djd=1-72-2799-0; unpl=V2_ZzNtbUsDRRwhAEZXfh5cUWIFG1USAkFFdQ4VUXIaWVdnABEPclRCFX0URlRnGVwUZwIZXkBcQhdFCEdkeBBVAWMDE1VGZxBFLV0CFSNGF1wjU00zQwBBQHcJFF0uSgwDYgcaDhFTQEJ2XBVQL0oMDDdRFAhyZ0AVRQhHZHsbWQZuChdYRFJzJXI4dmRyGlUCYQEiXHJWc1chVEFdeRpaBioDEFhBXkoQcA5DZHopXw%3d%3d; __jdv=76161171|baidu-pinzhuan|t_288551095_baidupinzhuan|cpc|0f3d30c8dba7459bb52f2eb5eba8ac7d_0_8e78e912461e4789ad3a17b4824c122c|1573438988187; __jda=122270672.1342884474.1568857058.1573271812.1573438988.18; __jdc=122270672; 3AB9D23F7A4B3C9B=4PFOE7YRYMBCJARAACFDMACWRPBQLCMUZI2KCG5LYJZPHDLZJ6RP2UTRQJECD2VOPDWR4QDPHG27LGM54A2YU5RREA; shshshfp=05bd1f8771fac98bc434e4f64273ce8b; listck=7fecc6cf9704f1375fe8495d6f662ffd; _gcl_au=1.1.285951031.1573439265; __jdb=122270672.6.1342884474|18.1573438988; shshshsID=2ed194eabc3c4f9c0c06c4b18e4ff17e_5_1573439385602',
        'if-modified-since': 'Mon, 11 Nov 2019 02:27:40 GMT',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'none',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.97 Safari/537.36'
    }
    response = requests.get(url, headers=headers)
    html1 = html.etree.HTML(response.text)
    plist = ['https:' + i for i in html1.xpath('//div[@class="p-img"]/a/@href')]
    print(plist)


# 獲取商品價格
def get_price(sid):
    url = 'https://p.3.cn/prices/mgets?skuIds=' + sid
    headers = {

        'authority': 'p.3.cn',
        'method': 'GET',
        'path': '/' + url.split('/')[-1],
        'scheme': 'https',
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3',
        'accept-encoding': 'gzip, deflate, br',
        'accept-language': 'zh-CN,zh;q=0.9',
        'cache-control': 'max-age=0',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'none',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.97 Safari/537.36'
    }
    response = requests.get(url, headers=headers)
    jsons = json.loads(response.text[0:-1])
    price = jsons[0]['p']
    if price == '-1.00':
        return "商品已售完"
    else:
        return price


# 獲取商品評價數
def get_comment(sid):
    url = 'https://club.jd.com/comment/productCommentSummaries.action?referenceIds=' + sid  # sid就是商品url鏈接的那串數字，比如：https://item.jd.com/4526055.html,4526055就是sid
    headers = {

        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3',
        'Accept-Encoding': 'gzip, deflate, br',
        'Accept-Language': 'zh-CN,zh;q=0.9',
        'Cache-Control': 'max-age=0',
        'Connection': 'keep-alive',
        'Cookie': 'shshshfpa=5c6cc71b-f7c9-c599-4cf2-b2c77ee0ff76-1568857061; __jdu=1342884474; shshshfpb=z7w%20Zoy0K6j7B5LKkhdAtYw%3D%3D; pinId=rRxdLVRyxcB4XFEJGa59I7V9-x-f3wj7; TrackID=1liVQSk1qNZWq_Ga8sbgqj-cYmyMpu5UDkT_Ygy0C5PgOITxNMb2QT0kd0tJGMUuCHDOoL1cHAxkNW5WKWj9vqX7huGlNhOFUXy737p4NXeUIvIzbXXY-qTBCqmq7VwKv; areaId=1; ipLoc-djd=1-72-2799-0; unpl=V2_ZzNtbUsDRRwhAEZXfh5cUWIFG1USAkFFdQ4VUXIaWVdnABEPclRCFX0URlRnGVwUZwIZXkBcQhdFCEdkeBBVAWMDE1VGZxBFLV0CFSNGF1wjU00zQwBBQHcJFF0uSgwDYgcaDhFTQEJ2XBVQL0oMDDdRFAhyZ0AVRQhHZHsbWQZuChdYRFJzJXI4dmRyGlUCYQEiXHJWc1chVEFdeRpaBioDEFhBXkoQcA5DZHopXw%3d%3d; __jdv=76161171|baidu-pinzhuan|t_288551095_baidupinzhuan|cpc|0f3d30c8dba7459bb52f2eb5eba8ac7d_0_8e78e912461e4789ad3a17b4824c122c|1573438988187; __jdc=122270672; 3AB9D23F7A4B3C9B=4PFOE7YRYMBCJARAACFDMACWRPBQLCMUZI2KCG5LYJZPHDLZJ6RP2UTRQJECD2VOPDWR4QDPHG27LGM54A2YU5RREA; shshshfp=05bd1f8771fac98bc434e4f64273ce8b; _gcl_au=1.1.285951031.1573439265; shshshsID=3a388fab20722fd601b01a37ad2f8b45_1_1573449585481; __jda=122270672.1342884474.1568857058.1573444194.1573449586.20; __jdb=122270672.1.1342884474|20.1573449586',
        'Host': 'club.jd.com',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
        'Upgrade-Insecure-Requests': '1',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.97 Safari/537.36'
    }
    response = requests.get(url, headers=headers)
    jsons = json.loads(response.text)
    comment = jsons['CommentsCount'][0]['CommentCount']
    return comment


# 獲取商品詳細信息
def get_message(url):
    hz = url.split('/')[-1]
    path = '/' + hz
    sid = hz.split('.')[0]
    headers = {
        'authority': 'item.jd.com',
        'method': 'GET',
        'path': path,
        'scheme': 'https',
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3',
        'accept-encoding': 'gzip, deflate, br',
        'accept-language': 'zh-CN,zh;q=0.9',
        'cache-control': 'max-age=0',
        'cookie': 'shshshfpa=5c6cc71b-f7c9-c599-4cf2-b2c77ee0ff76-1568857061; __jdu=1342884474; shshshfpb=z7w%20Zoy0K6j7B5LKkhdAtYw%3D%3D; pinId=rRxdLVRyxcB4XFEJGa59I7V9-x-f3wj7; TrackID=1liVQSk1qNZWq_Ga8sbgqj-cYmyMpu5UDkT_Ygy0C5PgOITxNMb2QT0kd0tJGMUuCHDOoL1cHAxkNW5WKWj9vqX7huGlNhOFUXy737p4NXeUIvIzbXXY-qTBCqmq7VwKv; areaId=1; ipLoc-djd=1-72-2799-0; unpl=V2_ZzNtbUsDRRwhAEZXfh5cUWIFG1USAkFFdQ4VUXIaWVdnABEPclRCFX0URlRnGVwUZwIZXkBcQhdFCEdkeBBVAWMDE1VGZxBFLV0CFSNGF1wjU00zQwBBQHcJFF0uSgwDYgcaDhFTQEJ2XBVQL0oMDDdRFAhyZ0AVRQhHZHsbWQZuChdYRFJzJXI4dmRyGlUCYQEiXHJWc1chVEFdeRpaBioDEFhBXkoQcA5DZHopXw%3d%3d; __jdv=76161171|baidu-pinzhuan|t_288551095_baidupinzhuan|cpc|0f3d30c8dba7459bb52f2eb5eba8ac7d_0_8e78e912461e4789ad3a17b4824c122c|1573438988187; __jda=122270672.1342884474.1568857058.1573271812.1573438988.18; __jdc=122270672; 3AB9D23F7A4B3C9B=4PFOE7YRYMBCJARAACFDMACWRPBQLCMUZI2KCG5LYJZPHDLZJ6RP2UTRQJECD2VOPDWR4QDPHG27LGM54A2YU5RREA; shshshfp=05bd1f8771fac98bc434e4f64273ce8b; _gcl_au=1.1.285951031.1573439265; shshshsID=2ed194eabc3c4f9c0c06c4b18e4ff17e_6_1573440208520; __jdb=122270672.8.1342884474|18.1573438988',
        'if-modified-since': 'Mon, 11 Nov 2019 02:43:25 GMT',
        'referer': 'https://list.jd.com/list.html?cat=1320,5019,15053',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.97 Safari/537.36'
    }
    response = requests.get(url, headers=headers)
    html1 = html.etree.HTML(response.text)
    plist = html1.xpath('//ul[@class="parameter2 p-parameter-list"]/li/text()')  # 獲取商品詳情
    if plist:  # 針對除海囤全球
        plist.append(''.join(html1.xpath('//div[@class="name"]/a/text()')))  # 店鋪名稱
        plist.append(''.join(html1.xpath('//ul[@id="parameter-brand"]/li/a/text()')))  # 品牌名稱
        plist.append(get_price(sid))  # 價格
        plist.append(get_comment(sid))  # 評價數
    else:  # 針對海囤全球
        plist = html1.xpath('//ul[@class="parameter2"]/li/text()')
        plist.append(
            ''.join(html1.xpath('//strong[@clstag="shangpin|keycount|product|dianpu_oversea"]/a/text()')))  # 店鋪名稱
        plist.append(''.join(html1.xpath('//ul[@class="parameter2"]/li//a/text()')))  # 品牌名稱
        plist.append(get_price(sid))  # 價格
        plist.append(get_comment(sid))  # 評價數
    return plist


# 獲取賴加載數據參數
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


# 获取賴加載请求连接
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
        B = B + "&show_items=" + ','.join(container_obj.xpath('//ul[contains(@class,"gl-warp")]/li[@' + G + ']'))
    return B


# 翻页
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


# 針對有賴加載的京東頁面
def get_url2(page_num, page_param):
    url = "https://search.jd.com/"
    page_url = url + page_param
    headers = {

        'authority': 'search.jd.com',
        'method': 'GET',
        'path': '/' + page_param,
        'scheme': 'https',
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3',
        'accept-encoding': 'gzip, deflate, br',
        'accept-language': 'zh-CN,zh;q=0.9',
        'cache-control': 'max-age=0',
        'cookie': 'shshshfpa=5c6cc71b-f7c9-c599-4cf2-b2c77ee0ff76-1568857061; shshshfpb=z7w%20Zoy0K6j7B5LKkhdAtYw%3D%3D; xtest=5565.cf6b6759; qrsc=3; pinId=rRxdLVRyxcB4XFEJGa59I7V9-x-f3wj7; TrackID=1liVQSk1qNZWq_Ga8sbgqj-cYmyMpu5UDkT_Ygy0C5PgOITxNMb2QT0kd0tJGMUuCHDOoL1cHAxkNW5WKWj9vqX7huGlNhOFUXy737p4NXeUIvIzbXXY-qTBCqmq7VwKv; areaId=1; ipLoc-djd=1-72-2799-0; unpl=V2_ZzNtbUsDRRwhAEZXfh5cUWIFG1USAkFFdQ4VUXIaWVdnABEPclRCFX0URlRnGVwUZwIZXkBcQhdFCEdkeBBVAWMDE1VGZxBFLV0CFSNGF1wjU00zQwBBQHcJFF0uSgwDYgcaDhFTQEJ2XBVQL0oMDDdRFAhyZ0AVRQhHZHsbWQZuChdYRFJzJXI4dmRyGlUCYQEiXHJWc1chVEFdeRpaBioDEFhBXkoQcA5DZHopXw%3d%3d; __jdv=76161171|baidu-pinzhuan|t_288551095_baidupinzhuan|cpc|0f3d30c8dba7459bb52f2eb5eba8ac7d_0_8e78e912461e4789ad3a17b4824c122c|1573438988187; user-key=2255241e-ef8a-41f1-870a-e532de675198; cn=0; 3AB9D23F7A4B3C9B=4PFOE7YRYMBCJARAACFDMACWRPBQLCMUZI2KCG5LYJZPHDLZJ6RP2UTRQJECD2VOPDWR4QDPHG27LGM54A2YU5RREA; __jdu=1342884474; _gcl_au=1.1.1673204888.1573896089; mt_xid=V2_52007VwMQV15RW18aTxxsVTcAQVJVWFZGFhkfVBliUUJSQVFaCk9VGVkBYlZBAA9bUV9MeRpdBW8fElJBWFtLH0kSXw1sARBiX2hSahZMGV8GZQMVVm1YVF4b; __jda=122270672.1342884474.1568857058.1574066075.1574068886.45; __jdc=122270672; shshshfp=a5cbf838eea824c782a9a7a3809e73ef; rkv=V0500; __jdb=122270672.5.1342884474|45.1574068886; shshshsID=77f49fee8b3efadff885bbb99a9693ef_4_1574070380090',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.97 Safari/537.36'
    }
    response = requests.get(page_url, headers=headers)
    htm = response.content.decode('utf-8')
    htmls = html.etree.HTML(htm)
    url_list = []
    for i in htmls.xpath('//div[@class="p-img"]/a/@href'):
        if 'https' in i:
            url_list.append(i)
        else:
            url_list.append('https:' + i)
    init_param, base_url = get_params(htm)
    scroll_param = scroll(init_param, htm, base_url)
    scroll_url = url + scroll_param
    headers = {

        'authority': 'search.jd.com',
        'method': 'GET',
        'path': '/' + scroll_param,
        'scheme': 'https',
        'accept': '*/*',
        'accept-encoding': 'gzip, deflate, br',
        'accept-language': 'zh-CN,zh;q=0.9',
        'cookie': 'shshshfpa=5c6cc71b-f7c9-c599-4cf2-b2c77ee0ff76-1568857061; shshshfpb=z7w%20Zoy0K6j7B5LKkhdAtYw%3D%3D; xtest=5565.cf6b6759; qrsc=3; pinId=rRxdLVRyxcB4XFEJGa59I7V9-x-f3wj7; TrackID=1liVQSk1qNZWq_Ga8sbgqj-cYmyMpu5UDkT_Ygy0C5PgOITxNMb2QT0kd0tJGMUuCHDOoL1cHAxkNW5WKWj9vqX7huGlNhOFUXy737p4NXeUIvIzbXXY-qTBCqmq7VwKv; areaId=1; ipLoc-djd=1-72-2799-0; unpl=V2_ZzNtbUsDRRwhAEZXfh5cUWIFG1USAkFFdQ4VUXIaWVdnABEPclRCFX0URlRnGVwUZwIZXkBcQhdFCEdkeBBVAWMDE1VGZxBFLV0CFSNGF1wjU00zQwBBQHcJFF0uSgwDYgcaDhFTQEJ2XBVQL0oMDDdRFAhyZ0AVRQhHZHsbWQZuChdYRFJzJXI4dmRyGlUCYQEiXHJWc1chVEFdeRpaBioDEFhBXkoQcA5DZHopXw%3d%3d; __jdv=76161171|baidu-pinzhuan|t_288551095_baidupinzhuan|cpc|0f3d30c8dba7459bb52f2eb5eba8ac7d_0_8e78e912461e4789ad3a17b4824c122c|1573438988187; user-key=2255241e-ef8a-41f1-870a-e532de675198; cn=0; 3AB9D23F7A4B3C9B=4PFOE7YRYMBCJARAACFDMACWRPBQLCMUZI2KCG5LYJZPHDLZJ6RP2UTRQJECD2VOPDWR4QDPHG27LGM54A2YU5RREA; __jdu=1342884474; shshshfp=a5cbf838eea824c782a9a7a3809e73ef; __jda=122270672.1342884474.1568857058.1573810050.1573882929.36; __jdc=122270672; rkv=V0500; __jdb=122270672.2.1342884474|36.1573882929; shshshsID=3dd9131907c755c9afd6391d2b1e7c01_2_1573882940497',
        'referer': page_url,
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.97 Safari/537.36',
        'x-requested-with': 'XMLHttpRequest'
    }
    response = requests.get(scroll_url, headers=headers)
    htm = response.content.decode('utf-8')
    htmls = html.etree.HTML(htm)
    for i in htmls.xpath('//div[@class="p-img"]/a/@href'):
        if 'https' in i:
            url_list.append(i)
        else:
            url_list.append('https:' + i)
    new_page_param = page(page_num + 2, init_param, base_url)
    return [url_list, new_page_param]


if __name__ == '__main__':
    lazy = True  # 是否存在賴加載
    t = 1
    url = "https://search.jd.com/Search?keyword=%E6%89%8B%E6%9C%BA&enc=utf-8&wq=s%27ji&pvid=f9e2418651b647d28bdee9eaf3e7d6da"
    # url = "https://search.jd.com/Search?keyword=%E6%89%8B%E6%9C%BA&enc=utf-8&wq=s%27ji&pvid=f9e2418651b647d28bdee9eaf3e7d6da"
    for i in range(1, 100 * 2, 2):
        print(i)
        if lazy:  # 存在賴加載就使用get_url2，否則使用get_url
            url_list, page_param = get_url2(i, url.split('/')[-1]) if i == 1 else get_url2(i, page_param)
        else:
            url_list = get_url(url, i) if i == 1 else get_url(url, i - t)
            t = t + 1
        for url in url_list:
            print(get_message(url))
