# 获取赖加载数据参数
import re
from xml import etree


def get_params(html_data):
    # html_data：网页的源码，从里面提取出数据
    html = etree.HTML(html_data)
    init_script = html.xpath('//script/text()')[5]
    param_script = html.xpath('//script/text()')[2]
    params = re.findall(r".*log_id:'(.*?)',.*SEARCH.base_url='(.*)';.*", param_script,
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
    param = []
    param.append(init_params)
    param.append(base_url)
    return param
