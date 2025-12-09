import os
import sys
from PIL import Image
import time

def is_black(pixel, threshold=10):
    """
    Checks if a pixel is 'black' within a certain threshold.
    Pixel can be a tuple (R, G, B) or (R, G, B, A) or int (grayscale).
    """
    if isinstance(pixel, int):
        return pixel <= threshold
    
    # Check RGB channels
    r, g, b = pixel[:3]
    return r <= threshold and g <= threshold and b <= threshold

def get_crop_bounds(img, threshold=10):
    """
    Calculates the left and right crop boundaries.
    """
    width, height = img.size
    pixels = img.load()
    
    left_bound = 0
    right_bound = width
    
    # Scan from left
    for x in range(width):
        is_col_black = True
        for y in range(height):
            if not is_black(pixels[x, y], threshold):
                is_col_black = False
                break
        if not is_col_black:
            left_bound = x
            break
            
    # Scan from right
    for x in range(width - 1, -1, -1):
        is_col_black = True
        for y in range(height):
            if not is_black(pixels[x, y], threshold):
                is_col_black = False
                break
        if not is_col_black:
            right_bound = x + 1 # +1 because crop second arg is exclusive
            break
            
    return left_bound, right_bound

def process_images(input_folder):
    if not os.path.exists(input_folder):
        print(f"Error: Folder '{input_folder}' does not exist.")
        return

    output_folder = input_folder.rstrip(os.sep) + "_cropped"
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"Created output folder: {output_folder}")
    else:
        print(f"Output folder exists: {output_folder}")

    supported_exts = ('.png', '.jpg', '.jpeg', '.bmp', '.tiff', '.webp')
    
    files = [f for f in os.listdir(input_folder) if f.lower().endswith(supported_exts)]
    total_files = len(files)
    
    print(f"Found {total_files} images to process.")
    
    processed_count = 0
    skipped_count = 0
    
    for i, filename in enumerate(files):
        src_path = os.path.join(input_folder, filename)
        dst_path = os.path.join(output_folder, filename)
        
        if os.path.exists(dst_path):
            # print(f"Skipping {filename} (already exists)")
            skipped_count += 1
            continue
            
        try:
            with Image.open(src_path) as img:
                # Convert to RGB to ensure consistent pixel access if needed (optional)
                # But keeping original mode is usually better. 
                # We just handle pixel access carefully in is_black.
                
                left, right = get_crop_bounds(img)
                
                # If image is fully black or no crop needed
                if left >= right:
                    print(f"Warning: {filename} seems fully black or empty. Copying as is.")
                    img.save(dst_path)
                elif left == 0 and right == img.size[0]:
                    # No crop needed
                    img.save(dst_path)
                else:
                    # Crop: (left, top, right, bottom)
                    cropped_img = img.crop((left, 0, right, img.size[1]))
                    cropped_img.save(dst_path)
                
                processed_count += 1
                
                # Simple progress indicator
                print(f"[{i+1}/{total_files}] Processed {filename}")
                
        except Exception as e:
            print(f"Failed to process {filename}: {e}")

    print("-" * 30)
    print("Processing complete!")
    print(f"Processed: {processed_count}")
    print(f"Skipped:   {skipped_count}")
    print(f"Total:     {total_files}")
    print(f"Output:    {output_folder}")

import tkinter as tk
from tkinter import filedialog

def select_folder_gui():
    root = tk.Tk()
    root.withdraw() # Hide the main window
    folder_selected = filedialog.askdirectory(title="処理する画像フォルダを選択してください")
    return folder_selected

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Folder path not provided. Opening selection dialog...")
        try:
            input_folder = select_folder_gui()
            if input_folder:
                print(f"Selected: {input_folder}")
            else:
                print("Selection cancelled.")
        except Exception as e:
            print(f"Could not open GUI dialog: {e}")
            input_folder = input("Please enter the path to the image folder: ").strip().strip('"')
    else:
        input_folder = sys.argv[1]
    
    if input_folder:
        process_images(input_folder)
        input("\nPress Enter to exit...")
    else:
        print("No folder provided. Exiting.")
        time.sleep(2)
