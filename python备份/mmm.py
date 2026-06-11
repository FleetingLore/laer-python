import json, re

class val:
    def __init__(self):
        with open("val.json",'r') as file: self.v_=json.load(file)
    
    def vale(self,su):
        self.v_=su
        with open("val.json",'w') as file: json.dump(self.v_, file)
        print(f"val_[{self.v_}]")
    def rool(self):
        self.v_="1"
        print("release")
        with open("val.json",'w') as file: json.dump(self.v_, file)
        print(f"val_[{self.v_}]")
v=val()

def main():
    while True:
        print()
        ln = input("\033[92m_")
        if ln=="": break  #退出
        elif ln=="rool": v.rool()  #重置
        elif lm:=re.match(r"vale (\d+)", ln): v.vale(lm.group(1))  #修改
        else:print("\033[93m_")
try: main()
except Exception: print("\033[93m_")