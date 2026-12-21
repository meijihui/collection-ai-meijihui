from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.edge.options import Options
import time
import json
import csv
options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)
service = Service(EdgeChromiumDriverManager().install())
web = webdriver.Edge(service=service, options=options)
url = "https://www.zhihu.com"
web.get(url)
time.sleep(5)
with open('zhihu_cookies.json', 'r') as f:
    cookies = json.load(f)
    for cookie in cookies:
        if 'zhihu.com' in cookie.get('domain', ''):
            try:
                web.add_cookie(cookie)
            except Exception as e:
                print(f"跳过无效Cookie: {e}")
web.refresh()
time.sleep(5)
box = web.find_elements(By.XPATH, '//*[@id="Popover1-toggle"]')[0]
box.send_keys('CS2')
box.send_keys(Keys.ENTER)
time.sleep(5)
urls = []
while len(urls) < 20:
    for a in web.find_elements(By.XPATH, '//div[contains(@class,"SearchResult-Card") or contains(@class,"List-item")]//a[contains(@href,"/question/")]'):
        link = a.get_attribute("href")
        if link != "" and "/answer/" in link:
            link = link.split("/answer/")[0]
        if link != "" and link not in urls:
            urls.append(link)

    web.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(3)
urls = urls[:20]

def click_all_show_more():
    for _ in range(3):
        buttons = web.find_elements(By.XPATH, '//*[contains(text(), "显示全部")]')
        if not buttons:
            break
        for btn in buttons:
            try:
                btn.click()
            except:
                pass
        time.sleep(2)
rows = []

for u in urls:
    web.get(u)
    time.sleep(5)
    print("正在打开:", u)

    click_all_show_more()
    time.sleep(2)

    qname = web.title
    if ' - 知乎' in qname:
        qname = qname.split(' - 知乎')[0]
    if qname.startswith("(") and ") " in qname:
        qname = qname.split(") ", 1)[1]

    d = web.find_elements(By.XPATH, '//div[contains(@class,"QuestionRichText")]')
    if d:
        qdetail=d[0].text
    else:
        qdetail=""
    qdetail = qdetail.replace("显示全部", "").replace("…", "").strip()

    for i in range(20):
        n = len(web.find_elements(By.XPATH, '//div[contains(@class,"List-item")]'))
        if n >= 10:
            break
        web.execute_script("window.scrollTo(0, document.body.scrollHeight)")
        time.sleep(1)
        web.execute_script("window.scrollBy(0, -800)")
        time.sleep(1)
        web.execute_script("window.scrollTo(0, document.body.scrollHeight)")
        time.sleep(3)
        for _ in range(10):
            time.sleep(0.5)
            if len(web.find_elements(By.XPATH, '//div[contains(@class,"List-item")]')) > n:
                break
        else:
            break
    click_all_show_more()
    time.sleep(2)
    for item in web.find_elements(By.XPATH, '//div[contains(@class,"List-item")]')[:10]:
        b = item.find_elements(By.XPATH, './/div[contains(@class,"RichContent-inner")]')
        if b and b[0].text.strip():
            rows.append({"问题名": qname, "问题具体内容": qdetail, "回答信息": b[0].text})
    print("完成:", qname[:20], "累计", len(rows), "行")
with open("zhihu_hw.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=["问题名", "问题具体内容", "回答信息"])
    w.writeheader()
    w.writerows(rows)
print("完成，共", len(rows), "行")
web.quit()