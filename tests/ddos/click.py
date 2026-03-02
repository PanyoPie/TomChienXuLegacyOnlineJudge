import requests

a = requests.get("https://hw.io.vn/api/click")
print(a.json())