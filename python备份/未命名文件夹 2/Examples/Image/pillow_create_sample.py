from PIL import Image, ImageDraw, ImageFont

# Create a new image with a white background
width, height = 300, 200
background_color = (255, 255, 255)
image = Image.new("RGB", (width, height), background_color)

# Initialize the drawing context
draw = ImageDraw.Draw(image)

# Draw a colored rectangle
rectangle_color = (0, 128, 255)
rectangle_coordinates = [(50, 50), (250, 150)]
draw.rectangle(rectangle_coordinates, fill=rectangle_color)

# Draw text on the image
text = "Sample Image"
font = ImageFont.load_default()  # You can use a different font if needed
text_color = (255, 255, 255)
text_position = (100, 100)
draw.text(text_position, text, fill=text_color, font=font)

# Save the image to a file
image.save("sample_image.png")

# Display the image
image.show()

