from PIL import Image

# Correcting the file path issue
img = Image.open(r"C:\Users\jinso\Desktop\PYTHON\assignment\image processing\pic.jpg")  # Using raw string

image = img.copy()
height = image.height
width = image.width
print(width, height)

for x in range(1, width - 1):
    for y in range(1, height - 1):
        (r0, g0, b0) = image.getpixel((x, y))
        (rl, gl, bl) = image.getpixel((x - 1, y))  # Left
        (rr, gr, br) = image.getpixel((x + 1, y))  # Right
        (ra, ga, ba) = image.getpixel((x, y - 1))  # Above
        (rb, gb, bb) = image.getpixel((x, y + 1))  # Below
        
        avg_r = (r0 + rl + rr + ra + rb) // 5
        avg_g = (g0 + gl + gr + ga + gb) // 5
        avg_b = (b0 + bl + br + ba + bb) // 5
        
        image.putpixel((x, y), (avg_r, avg_g, avg_b))

img.show()    # Show original image
image.show()  # Show blurred image
