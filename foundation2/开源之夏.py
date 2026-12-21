import requests
from lxml import etree
import json
url='https://summer.ospp.ac.cn/api/getProList'
headers={'User-Agent':
             'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36 Edg/157.0.0.0'
         ,'Content-Type': 'application/json'}
data = {
    "supportLanguage": [],
    "techTag": [],
    "programmingLanguageTag": [],
    "completionTime": [],
    "difficulty": [],
    "lang": "zh",
    "orgName": [],
    "pageNum": 1,
    "pageSize": 50,
    "programName": "",
    "programType": 1,
    }
detail_url = 'https://summer.ospp.ac.cn/api/getProDetail'
resp=requests.post(url,json=data,headers=headers)
result=resp.json()
row=result["rows"]
for item in row:
    program_id = item["programCode"]
    data_={
        "programId": program_id,
        "type": "org"}
    resp_detail=requests.post(detail_url,json=data_,headers=headers)
    detail = resp_detail.json()
    print("项目名称:", detail.get("programName"))
    print("项目简述:")
    print("难度:", item.get("difficulty"))

    tag = item["techTag"]
    if isinstance(tag, str):
        tag = json.loads(tag)
    print("项目标签:")
    for t in tag:
        print(t[1], end=", ")
    print()
    desc = detail.get("programDesc") or ""
    root = etree.HTML(desc)
    print("项目简介")
    for p in root.xpath("//p"):
        line = p.xpath("string(.)").strip()
        if line:
            print(line)
    print("产出要求:")
    for output in detail["outputRequirement"]:
        if output is None:
            continue
        print(output["title"])
    print("技术要求:")
    for goal in detail["techRequirement"]:
        if goal is None:
            continue
        print(goal["title"])
    print("-"*60)