import requests
from lxml import html
from JDDependency_loading.jdDependency import get_params, scroll, page


def get_url2(page_num, page_param):
    url = "https://search.jd.com/"
    page_url = url + page_param
    headers = {
        'authority': 'search.jd.com',
        'method': 'GET',
        'path': '/' + page_param,
        'scheme': 'https',
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
        'accept-encoding': 'gzip, deflate, br',
        'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'cache-control': 'max-age=0',
        'cookie': '__jdv=122270672|direct|-|none|-|1657681775183; __jdu=1657681775180533060872; areaId=1; shshshfpa=6e563273-3367-0574-4a33-dfd7055afa0c-1657681939; shshshfpb=duUaRvVHrAjSFNdkxFXdV8A; rkv=1.0; qrsc=3; PCSYCityID=CN_110000_110100_0; ipLoc-djd=1-2802-54745-0; __jdc=122270672; ip_cityCode=2802; __jda=122270672.1657681775180533060872.1657681775.1657712438.1657723898.8; __jdb=122270672.1.1657681775180533060872|8.1657723898; shshshfp=e9a53d2b76ee1d794d062c7e33cae348; shshshsID=42248d6a93dc5f6aadb15b0c69a0b3cf_1_1657723898412; 3AB9D23F7A4B3C9B=FPQX76SW2RFHV7ZGK3TRCVDS4ZVZUV6V3VCQJ52G6SHZJKFTKYV6GJILOGUV4VB7G5QO42THSIDFZWMWODNOBKV64Y',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/103.0.0.0 Safari/537.36'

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


if __name__ == "__main__":
    url = "https://search.jd.com/Search?keyword=%E6%89%8B%E6%9C%BA&enc=utf-8&wq=%E6%89%8B%E6%9C%BA&pvid=8858151673f941e9b1a4d2c7214b2b52"
    for i in range(1, 100 * 2, 2):
        # url_list, page_param = get_url2(i, 'Search?keyword=%E6%89%8B%E6%9C%BA&enc=utf-8&wq=%E6%89%8B%E6%9C%BA&pvid=8858151673f941e9b1a4d2c7214b2b52')
        url_list, page_param = get_url2(i, url.split('/')[-1]) if i == 1 else get_url2(i, page_param)
        print(url_list)
        print(len(url_list))
