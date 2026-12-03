import requests
url="http://video.com/movie.mp4"
response = requests.get(url)
with open('movie.mp4','wb') as f:
    f.write(response.content)
