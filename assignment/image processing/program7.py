# Inverting an image
from PIL import Image

# Open the image file
image = Image.open(r"C:\Users\jinso\Desktop\PYTHON\assignment\image processing\pic.jpg")


# Display the original image
image.show()

# Get image dimensions
width, height = image.size

# Process each pixel to invert the colors
for i in range(width):
    for j in range(height):
        # Get the RGB values of the pixel
        (r, g, b) = image.getpixel((i, j))

        # Print the original RGB values (optional)
        print(r, g, b)

        # Invert the colors by subtracting each component from 255
        image.putpixel((i, j), (255 - r, 255 - g, 255 - b))

# Display the inverted image
image.show()

# Save the inverted image
image.save("inverted.jpg")

# Open and display the saved inverted image
image = Image.open("inverted.jpg")
image.show()
