from selenium import webdriver
from selenium.webdriver.edge.service import Service
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time
import json
service = Service(EdgeChromiumDriverManager().install())
web = webdriver.Edge(service=service)
url = "https://www.zhihu.com/question/1952155608024352734/answer/2100689151112778666"
web.get("https://www.zhihu.com")

print("请在弹出的浏览器中扫码登录...")
time.sleep(20)
cookies = web.get_cookies()
with open('zhihu_cookies.json', 'w') as f:
    json.dump(cookies, f)
    print("Cookie 保存成功！下次不用扫码了。")

web.quit()