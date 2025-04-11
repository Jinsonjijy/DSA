from PIL import Image  # Imports PIL module

# Open an image file
image = Image.open(r"C:\Users\jinso\Desktop\PYTHON\assignment\image processing\pic.jpg")
  # Open method used to open different extension image files

# Print image dimensions
print("Width: ", image.width, "\nHeight: ", image.height)  # Prints the width and height of the given image

# Display the image
image.show()  # This method will show the image in any image viewer

# Read the R, G, B components of the pixel located at (0,0)
(r, g, b) = image.getpixel((0, 0))
print("Pixel Components:\n\tRed :", r, "\n\tGreen :", g, "\n\tBlue :", b)  # Prints the R, G, B component values

# Save the edited image to a given location
image.save("pic2.jpg")  

# Open and display the saved image
image = Image.open("pic2.jpg")
image.show()
