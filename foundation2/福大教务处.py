import requests
from lxml import etree
import csv
import time
data_list = []
url = "https://jwch.fzu.edu.cn/jxtz.htm"
base_url = "https://jwch.fzu.edu.cn/"
headers = {
    'User-Agent':
             'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36 Edg/157.0.0.0'
}
resp = requests.get(url, headers=headers)
resp.encoding = "utf-8"
html = etree.HTML(resp.text)
resp.close()
next_page = html.xpath("//a[text()='下页']/@href")
page_urls = []
page_urls.append(url)
if next_page:
    start = int(next_page[0].split("/")[-1].replace(".htm", ""))
    for page_num in range(start, 0, -1):
        url_page = base_url + "jxtz/" + str(page_num) + ".htm"
        page_urls.append(url_page)
for url_page in page_urls:
    page_resp = requests.get(url_page, headers=headers)
    page_resp.encoding = "utf-8"
    page_html = etree.HTML(page_resp.text)
    page_resp.close()
    items = page_html.xpath("//ul[@class='list-gl']//li")
    for item in items:
        link = item.xpath("./a/@href")[0]
        link = link.replace("../", "")
        if link.startswith("http"):
            detail_url = link
        else:
            detail_url = base_url + link
        pub_time = item.xpath("string(.//span[@class='doclist_time'])").strip()
        category_nodes = item.xpath('text()[contains(., "〖") or contains(., "【")]')
        category = ""
        if category_nodes:
            category = category_nodes[0].strip()
            category = category.replace("〖", "")
            category = category.replace("〗", "")
            category = category.replace("【", "")
            category = category.replace("】", "")
            category = category.strip()
        detail_resp = requests.get(detail_url, headers=headers)
        detail_resp.encoding = "utf-8"
        detail_html = etree.HTML(detail_resp.text)
        detail_resp.close()
        title = detail_html.xpath("string(/html/head/title)").strip()
        paragraphs = detail_html.xpath("//*[@id='detailCon']//p")
        clean_content = ""
        for p in paragraphs:
            content = p.xpath("string(.)").strip()
            if content:
                clean_content = clean_content + content + " "
        attachment_links = detail_html.xpath("//ul[contains(@style,'list-style-type:none')]//li//a[@href]")
        pairs = []
        for a in attachment_links:
            name = a.xpath("string(.)").strip()
            attachment_link = a.get("href")
            pairs.append(name + ":" + attachment_link)
        addtion = "None"
        if pairs:
            addtion = " | ".join(pairs)
        data_list.append({
            "分类": category,
            "标题": title,
            "时间": pub_time,
            "链接": detail_url,
            "正文": clean_content,
            "附件": addtion
        })
        print("已采集：" + title)
        if len(data_list) >= 500:
            break
        time.sleep(0.5)
    if len(data_list) >= 500:
        break
with open("jwch_news.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f,fieldnames=["分类", "标题", "时间", "链接", "正文", "附件"])
    writer.writeheader()
    writer.writerows(data_list)
print("采集完成，共 " + str(len(data_list)) + " 条通知")
