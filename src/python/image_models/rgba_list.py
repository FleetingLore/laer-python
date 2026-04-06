from PIL import Image
import json
from . import rgba_image

class RgbaList:
    def __init__(self, size_x, size_y):
        self.data = [
            [
                [
                    0,
                    0,
                    0,
                    0
                ] for x in range(size_x)
            ] for y in range(size_y)
        ]

        self.size_x = size_x
        self.size_y = size_y

    def to_rgba_image(self):
        target_image = rgba_image.RgbaImage(self.size_x, self.size_y)

        for y in range(self.size_y):
            for x in range(self.size_x):
                target_image.put_pixel(
                    x,
                    y,
                    self.get_pixel(x, y)[0],
                    self.get_pixel(x, y)[1],
                    self.get_pixel(x, y)[2],
                    self.get_pixel(x, y)[3]                    
                )

        return target_image

    def save_json(self, path):
        with open(path, 'w') as f:
            json.dump(self.data, f)
        
    def from_json(self, path):
        with open(path, 'r') as f:
            self.data = json.load(f)

    def get_pixel(self, pixel_x, pixel_y):
        return [
            self.data[pixel_y][pixel_x][0],
            self.data[pixel_y][pixel_x][1],
            self.data[pixel_y][pixel_x][2],
            self.data[pixel_y][pixel_x][3]
        ]

    def put_pixel(self, pixel_x, pixel_y, pixel_r, pixel_g, pixel_b, pixel_a):
        self.data[pixel_y][pixel_x][0] = pixel_r
        self.data[pixel_y][pixel_x][1] = pixel_g
        self.data[pixel_y][pixel_x][2] = pixel_b
        self.data[pixel_y][pixel_x][3] = pixel_a