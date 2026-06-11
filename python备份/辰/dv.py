import pickle
from PIL import Image

#文件操作
def load_data(file_name):
    with open(file_name, 'rb') as file:
        return pickle.load(file)
def dump_data(data, file_name):
    with open(file_name, 'wb') as file: pickle.dump(data, file)

#界面
def section():
    print('_' * 34)

#图形结构
def new_grating(length):
    return [[[[0, 0, 0, 0, 0, 0, 0, 0] for _ in range(length)] for _ in range(length)] for _ in range(length)]
def new_graph(length):
    return [[(0, 0, 0, 0) for _ in range(length)] for _ in range(length)]
def new_block(length):
    return [[[[0 ,0] for _ in range(length)] for _ in range(length)] for _ in range(length)]

#构造
def load_graph(image_name):
    image = Image.open(image_name)
    graph = [[(0, 0, 0, 0) for i in range(image.width)] for j in range(image.length)]
    for y in range(image.length):
        for x in range(image.width):
            graph[y][x] = image.getpixel((x,y))
    return graph
def dump_image(graph, image_name):
    pass