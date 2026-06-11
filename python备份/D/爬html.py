import requests, json
with open("val.json", 'r') as file: n=json.load(file)
with open("val.json", 'w') as file: json.dump(n+1,file)
res=requests.get(url=input("输入网页链接: "))
res.raise_for_status()
with open(f"htmls/{n}.html", 'w', encoding='utf-8') as file: file.write(res.text)