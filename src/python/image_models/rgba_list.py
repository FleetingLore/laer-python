from PIL import Image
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
                pixel = self.data[y][x]
                target_image.put_pixel(
                    x,
                    y,
                    pixel[0],
                    pixel[1],
                    pixel[2],
                    pixel[3]
                )

        return target_image

    # as *.json
    def save(self, path):
        pass