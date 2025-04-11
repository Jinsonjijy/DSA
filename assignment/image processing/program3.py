from PIL import Image
import random

# Create a new image with RGB mode and size 1920x1080
image = Image.new(mode="RGB", size=(1920, 1080))

# Display the blank image
image.show()

# Loop through each pixel of the image
for i in range(image.height):
    for j in range(image.width):
        if i % 1 == 0:  # Condition seems redundant, but keeping it as in the original code
            r = random.randint(0, 255)  # Generate random R value
            g = random.randint(0, 255)  # Generate random G value
            b = random.randint(0, 255)  # Generate random B value
            print(r, g, b)  # Print RGB values
            image.putpixel((j, i), (r, g, b))  # Set the pixel color

# Display the modified image
image.show()

# Save the generated image
image.save("create.jpg")

# Open and display the saved image
image = Image.open("create.jpg")
image.show()
