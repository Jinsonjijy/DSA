# Greyscale creation considering relative luminance proportions of green, red, and blue 
# (0.587, 0.299, and 0.114 respectively)
from PIL import Image

# Open the image file
image = Image.open(r"C:\Users\jinso\Desktop\PYTHON\assignment\image processing\pic.jpg")


# Display the original image
image.show()

# Get image dimensions
width, height = image.size

# Convert to grayscale using luminance formula
for i in range(width):
    for j in range(height):
        # Get the RGB values of the pixel
        (r, g, b) = image.getpixel((i, j))

        # Calculate the luminance value using the formula
        lum = int(r * 0.299 + g * 0.587 + b * 0.114)

        # Apply the grayscale value to the pixel
        image.putpixel((i, j), (lum, lum, lum))

# Display the modified grayscale image
image.show()

# Save the grayscale image
image.save("bnw.jpg")

# Open and display the saved grayscale image
image = Image.open("bnw.jpg")
image.show()
