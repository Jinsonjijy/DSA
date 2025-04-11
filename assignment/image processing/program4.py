# Greyscale image creation using average value
from PIL import Image

# Open the image file
image = Image.open(r"C:\Users\jinso\Desktop\PYTHON\assignment\image processing\pic.jpg")


# Display the original image
image.show()

# Print image dimensions (height and width)
print(image.height, image.width)

# Get image dimensions
width, height = image.size

# Convert to grayscale using average value
for i in range(width):
    for j in range(height):
        # Get the RGB values of the pixel
        (r, g, b) = image.getpixel((i, j))

        # Calculate the average grayscale value
        average_value = int((r + g + b) / 3)

        # Apply the grayscale value to the pixel
        image.putpixel((i, j), (average_value, average_value, average_value))

# Display the modified grayscale image
image.show()

# Save the grayscale image
image.save("bnw.jpg")

# Open and display the saved grayscale image
image = Image.open("bnw.jpg")
image.show()
