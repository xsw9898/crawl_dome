import time

from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver import ChromeOptions

# browser = webdriver.Chrome()
# browser = webdriver.Firefox()
# browser = webdriver.Edge()
# browser = webdriver.Safari()
# try:
#     browser.get('https://www.baidu.com')
#     input = browser.find_element(By.ID, 'kw')
#     input.send_keys('Python')
#     input.send_keys(Keys.ENTER)
#     wait = WebDriverWait(browser, 10)
#     wait.until(EC.presence_of_element_located((By.ID, 'content_left')))
#     print(browser.current_url)
#     print(browser.get_cookies())
#     print(browser.page_source)
# finally:
#     browser.close()

# browser.get('https://www.jiuxian.com')
# print(browser.page_source)
# input_first = browser.find_element(By.ID, 'wd')
# input_second = browser.find_element(by=By.CSS_SELECTOR, value='#wd')
# input_third = browser.find_element(by=By.XPATH, value='//*[@id="wd"]')
# print(input_first, input_second, input_third)
# lis = browser.find_elements(by=By.CSS_SELECTOR, value='.categoryBox li')
# print(lis)
#
# 节点交互
# input = browser.find_element(By.ID, 'wd')
# input.send_keys('茅台')
# time.sleep(1)
# input.clear()
# input.send_keys('容大酱')
# button = browser.find_element(by=By.CLASS_NAME, value='search-btn')
# button.click()
# browser.close()

# 动作链  拖拽
# url = 'http://www.runoob.com/try/try.php?filename=jqueryui-api-droppable'
# browser.get(url)
# browser.switch_to.frame('iframeResult')
# source = browser.find_element(by=By.CSS_SELECTOR, value='#draggable')
# target = browser.find_element(by=By.CSS_SELECTOR, value='#droppable')
# actions = ActionChains(browser)
# actions.drag_and_drop(source, target)
# actions.perform()
# 下拉
# browser.get('https://www.zhihu.com/explore')
# browser.execute_script('window.scrollTo(0,document.body.scrollHeight)')
# browser.execute_script('alert("To Bottom")')
# 获取属性
# url = 'https://spa2.scrape.center/'
# browser.get(url)
# logo = browser.find_element(by=By.CLASS_NAME, value='logo-image')
# print(logo)
# print(logo.get_attribute('src'))

# 获取文本 ID 位置 标签名 大小
# input = browser.find_element(by=By.CLASS_NAME, value='logo-title')
# print(input.text)
# print(input.id)
# print(input.location)
# print(input.tag_name)
# print(input.size)

# 切换Frame
# browser.switch_to.frame('iframeResult')
# try:
#     logo = browser.find_element(by=By.CLASS_NAME, value='logo')
# except NoSuchElementException:
#     print('NO logo')
# browser.switch_to.parent_frame()
# logo = browser.find_element(by=By.CLASS_NAME, value='logo')
# print(logo)
# print(logo.text)
# 延时等待
# browser.implicitly_wait(10)
# browser.get('https://spa2.scrape.center/')
# input = browser.find_element(by=By.CLASS_NAME, value='logo-image')
# print(input)

# browser.get('https://www.taobao.com')
# wait = WebDriverWait(browser, 10)
# input = wait.until(EC.presence_of_element_located((By.ID, 'q')))
# button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.btn-search')))
# print(input, button)

# 前进 后退
# browser.get('https://www.baidu.com/')
# browser.get('https://www.taobao.com/')
# browser.get('https://www.python.com/')
# browser.back()
# time.sleep(1)
# browser.forward()
# browser.close()

# Cookie
# browser.get('https://www.zhihu.com/explore')
# print(browser.get_cookies())
# browser.add_cookie({'name': 'name', 'domain': 'www.zhihu.com', 'value': 'germey'})
# print(browser.get_cookies())
# browser.delete_all_cookies()
# print(browser.get_cookies())

# 选项卡管理
# browser.get('https://www.baidu.com')
# browser.execute_script('window.open()')
# print(browser.window_handles)
# browser.switch_to.window(browser.window_handles[1])
# browser.get('https://www.taobao.com')
# time.sleep(1)
# browser.switch_to.window(browser.window_handles[0])
# browser.get('https://ptyhon.org')

# 异常处理
# try:
#     browser.get('https://www.baidu.com')
# except TimeoutError:
#     print('Time Out')
# try:
#     browser.find_element(By.ID, 'hello')
# except NoSuchElementException:
#     print('No Element')
# finally:
#     browser.close()

# 反屏蔽
# option = ChromeOptions()
# option.add_experimental_option('excludeSwitches', ['enable-automation'])
# option.add_experimental_option('useAutomationExtension', False)
# browser = webdriver.Chrome(options=option)
# browser.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument', {
#     'source': 'Object.defineProperty(navigator,"webdriver", {get: () => undefined})'
# })
# browser.get('https://antispider1.scrape.center/')

# 无头模式
option = ChromeOptions()
# option.add_argument('--headless')
browser = webdriver.Chrome(options=option)
browser.set_window_size(1366, 768)
browser.get('https://www.baidu.com')
browser.get_screenshot_as_file('preview.png')
