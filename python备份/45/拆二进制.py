with open(input("\033[94m_"), 'rb') as f: t=''.join(f'{byte:08b}' for byte in f.read()) 
with open("mu/"+input("\033[92m_")+".txt", 'w', encoding='utf-8') as f: f.write(t)