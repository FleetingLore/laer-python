# src/python/cudes_block/mod.py

class Block:
    def __init__(self):
        self.id = 0

class CubesLine:
    def __init__(self):
        self.blocks = list()

class CubesPlate:
    def __init__(self):
        self.lines = list()

class CubesBlock:
    def __init__(self):
        self.plates = list()
