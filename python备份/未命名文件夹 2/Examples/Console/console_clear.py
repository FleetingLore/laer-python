
from console import clear
import time

# ———————————————
# Carriage return
# _______________

for i in range(10):
    print(f"\r{i+1}", end="")
    time.sleep(0.1)

clear()

print("ok")
