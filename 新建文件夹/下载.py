import requests
urls=["http://music1.mp3", "http://music2.mp3"]
for url in urls:
    response = requests.get(url)
    print(response.url)
    with open("music1.mp3", "wb") as f:
        f.write(response.content)
        print(f"{url}下载成功")