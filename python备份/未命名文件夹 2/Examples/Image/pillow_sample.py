
import PIL
from PIL import Image
PIL.Image = Image


# Open the image file
image_path = 'flower.png'  # Replace with the path to your image file
image = Image.open(image_path)

# Display the image
print(image.format, image.size, image.mode)

print("\n")
print("\n")
print("\n")

image.show()  # For standalone Python script

