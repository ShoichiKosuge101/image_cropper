from PIL import Image, ImageDraw
import os

def create_test_images():
    folder = "test_images"
    if not os.path.exists(folder):
        os.makedirs(folder)

    # Image 1: Red box with black borders
    img1 = Image.new('RGB', (200, 100), (0, 0, 0))
    # Paste a red box in the middle (50, 0) to (150, 100) -> 50px black on left/right
    draw = ImageDraw.Draw(img1)
    draw.rectangle([(50, 0), (149, 99)], fill=(255, 0, 0)) 
    img1.save(os.path.join(folder, "test1.png"))

    # Image 2: Green box with asymmetric borders
    img2 = Image.new('RGB', (200, 100), (0, 0, 0))
    # Left border 10px, Right border 90px
    # Content from 10 to 110
    draw = ImageDraw.Draw(img2)
    draw.rectangle([(10, 0), (109, 99)], fill=(0, 255, 0))
    img2.save(os.path.join(folder, "test2.jpg"))
    
    # Image 3: No borders (Full Blue)
    img3 = Image.new('RGB', (200, 100), (0, 0, 255))
    img3.save(os.path.join(folder, "test3.png"))

    print(f"Created test images in {folder}")

if __name__ == "__main__":
    create_test_images()
