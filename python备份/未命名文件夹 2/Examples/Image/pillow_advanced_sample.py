
from PIL import Image, ImageEnhance, ImageFilter, ImageChops, ImageOps

# Open an image
input_image = Image.open("flower.png")

# Resize the image
width, height = input_image.size
new_width = int(width * 0.5)
new_height = int(height * 0.5)
resized_image = input_image.resize((new_width, new_height))

print("\nResized\n")
resized_image.show()


# Rotate the image
rotated_image = resized_image.rotate(45)

print("\nRotated\n")
rotated_image.show()

# Blend two images with transparency
overlay_image = Image.new("RGBA", rotated_image.size, (255, 0, 0, 128))
blended_image = Image.alpha_composite(rotated_image.convert("RGBA"), overlay_image)

print("\nBlended\n")
blended_image.show()


# Enhance image brightness and contrast
enhancer = ImageEnhance.Brightness(blended_image)
brightened_image = enhancer.enhance(1.5)
print("\nBrightened\n")
brightened_image.show()

enhancer = ImageEnhance.Contrast(brightened_image)
final_image = enhancer.enhance(1.2)

# Save the final image
#final_image.save("output.jpg")

# Display the final image
print("\nFinal\n")
final_image.show()

