import requests

url = input("请输入网页链接: ")
filename = "webpage_source.html"

response = requests.get(url)
response.raise_for_status()
with open(filename, 'w', encoding='utf-8') as file:file.write(response.text)
print(f"网页源代码已保存到 {filename}")