# Edge Detection using PIL (Python Imaging Library)
from PIL import Image
import os

# Function to compute the average grayscale value of an RGB pixel
def average(triple):
    (r, g, b) = triple
    return (r + g + b) // 3  # Convert RGB to grayscale

# Function to detect edges in an image
def detectEdges(image, amount):
    blackPixel = (0, 0, 0)   # Color for edges
    whitePixel = (255, 255, 255)  # Background color

    # Create a copy of the original image to modify
    new = image.copy()

    # Iterate through the image pixels, excluding the last row and first column
    for y in range(1, image.height - 1):
        for x in range(1, image.width):

            # Get the RGB values of the current, left, and bottom pixels
            oldPixel = image.getpixel((x, y))
            leftPixel = image.getpixel((x - 1, y))
            bottomPixel = image.getpixel((x, y + 1))

            # Convert them to grayscale
            oldLum = average(oldPixel)
            leftLum = average(leftPixel)
            bottomLum = average(bottomPixel)

            # Compare brightness differences to detect edges
            if abs(oldLum - leftLum) > amount or abs(oldLum - bottomLum) > amount:
                new.putpixel((x, y), blackPixel)  # Mark edge in black
            else:
                new.putpixel((x, y), whitePixel)  # Mark non-edge in white

    return new  # Return the processed image

# Image file path (update it according to your system)
image_path = r"C:\Users\jinso\Desktop\PYTHON\assignment\image processing\pic.jpg"

# Check if the file exists before opening
if not os.path.exists(image_path):
    print(f"Error: The file '{image_path}' was not found. Please check the path.")
else:
    # Open the input image
    img = Image.open(image_path)

    # Apply edge detection with a threshold of 20
    edgeImg = detectEdges(img, 20)

    # Save the edge-detected image
    edgeImg.save(r"C:\Users\jinso\Desktop\PYTHON\assignment\image processing\pic1.jpg")

    # Show the original and processed images
    img.show()
    edgeImg.show()

    print("Edge detection complete. Saved as 'edge_detected.jpg'.")
