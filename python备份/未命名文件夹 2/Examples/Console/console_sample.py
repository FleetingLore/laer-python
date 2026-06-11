"""
The Python Editor's console can display colored output, images and progress bars.
"""

from console import clear
import time

# ———————————————
# Carriage return
# _______________

for i in range(20):
    print(f"\r{i+1}", end="")
    time.sleep(0.1)

clear()


# ——————
# Colors
# ______

for style in range(8):
    for fg in range(30,38):
        s1 = ""
        for bg in range(40,48):
            format = ";".join([str(style), str(fg), str(bg)])
            s1 += "\x1b[%sm %s \x1b[0m" % (format, format)
        print(s1)
    print("\n")
