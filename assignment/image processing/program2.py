from PIL import Image  # Imports PIL module

# Open the image file
image = Image.open(r"C:\Users\jinso\Desktop\PYTHON\assignment\image processing\pic.jpg")
# Use raw string (r"") to handle backslashes in Windows paths

# Print image dimensions
print("Width:", image.width, "\nHeight:", image.height)

# Display the image
image.show()  

# Read the RGB components of the pixel at (0,0)
(r, g, b) = image.getpixel((0, 0))
print("Red value:", r, "\nGreen value:", g, "\nBlue value:", b)

# Get the middle height of the image
y = image.height // 2  

# Draw a horizontal RGB line across the center of the image
for x in range(image.width):
    image.putpixel((x, y - 1), (255, 0, 0))  # Red pixel
    image.putpixel((x, y), (0, 255, 0))  # Green pixel
    image.putpixel((x, y + 1), (0, 0, 255))  # Blue pixel

# Display the modified image
image.show()  

# Save the edited image to a new location
image.save(r"e:\pic1.jpg")  

# Open and display the saved image
image = Image.open(r"e:\pic1.jpg")
image.show()
