from PIL import Image
import os

def blur_image(image_path):
    if not os.path.exists(image_path):
        print(f"File not found: {image_path}")
        return None

    img = Image.open(image_path)
    image = img.copy()
    width, height = image.size

    for x in range(1, width - 1):
        for y in range(1, height - 1):
            (r0, g0, b0) = image.getpixel((x, y))
            (rl, gl, bl) = image.getpixel((x - 1, y))  # Left
            (rr, gr, br) = image.getpixel((x + 1, y))  # Right
            (ra, ga, ba) = image.getpixel((x, y - 1))  # Above
            (rb, gb, bb) = image.getpixel((x, y + 1))  # Below
            (rd, gd, bd) = image.getpixel((x - 1, y - 1))  # Top-left
            (re, ge, be) = image.getpixel((x + 1, y - 1))  # Top-right
            (rf, gf, bf) = image.getpixel((x - 1, y + 1))  # Bottom-left
            (rg, gg, bg) = image.getpixel((x + 1, y + 1))  # Bottom-right

            avg_r = (r0 + rl + rr + ra + rb + rd + re + rf + rg) // 9
            avg_g = (g0 + gl + gr + ga + gb + gd + ge + gf + gg) // 9
            avg_b = (b0 + bl + br + ba + bb + bd + be + bf + bg) // 9

            image.putpixel((x, y), (avg_r, avg_g, avg_b))

    img.show()  # Show original image
    image.show()  # Show blurred image
    return image

# Provide the correct path to your image
image_path = r"C:\Users\jinso\Desktop\PYTHON\assignment\image processing\pic.jpg"
blurred_image = blur_image(image_path)
