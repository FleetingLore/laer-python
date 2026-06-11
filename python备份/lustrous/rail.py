#文件

import pickle

def dataload(file_name):
    with open(file_name, 'rb') as file:
        return pickle.load(file)

def datadump(data, file_name):
    with open(file_name, 'wb') as file: pickle.dump(data, file)