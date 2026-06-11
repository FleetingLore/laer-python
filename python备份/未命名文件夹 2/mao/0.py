import inspect
import pip
# 获取PIL库的源代码
source_code = inspect.getsource(pip)

# 将源代码写入到output.txt文件中
with open("pip.txt", "w") as file:
    file.write(source_code)