from PIL import Image

class RgbaImage:
    def __init__(self, size_x, size_y):
        self.data = Image.new("RGBA", (size_x, size_y), (0, 0, 0, 0))

        self.size_x = size_x
        self.size_y = size_y

    def to_rgba_list(self):
        target_list = [
            [
                [
                    0,
                    0,
                    0,
                    0
                ] for x in range(self.size_x)
            ] for y in range(self.size_y)
        ]

        for y in range(self.size_y):
            for x in range(self.size_x):
                pixel = self.get_pixel(x, y)
                target_list[y][x][0] = pixel[0]
                target_list[y][x][0] = pixel[1]
                target_list[y][x][0] = pixel[2]
                target_list[y][x][0] = pixel[3]
        
        return target_list


    def save_png(self, path):
        self.data.save(path)

    def from_png(self, path):
        return Image.open(path, "RGBA")

    def get_pixel(self, pixel_x, pixel_y):
        return self.data.getpixel((pixel_x, pixel_y))

    def put_pixel(self, pixel_x, pixel_y, pixel_r, pixel_g, pixel_b, pixel_a):
        self.data.putpixel((pixel_x, pixel_y), (pixel_r, pixel_g, pixel_b, pixel_a))