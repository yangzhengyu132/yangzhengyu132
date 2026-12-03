import requests,time
from lxml import etree
urls=[]
for i in range(0,226,25):
    send_url=f"https://book.douban.com/top250?start={i}"
    urls.append(send_url)
headers = {"user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 QQBrowser/22.3.7007.400"}
start=time.time()
for url in urls:
    response = requests.get(url=url,headers=headers)
    tree = etree.HTML(response.text)
    time.sleep(5)
    book = tree.xpath("(//div[@class='pl2']/a)[1]/@title")[0]
end = time.time()
print(f"总共花费时长为{end-start}")

