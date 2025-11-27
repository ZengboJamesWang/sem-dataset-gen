from PIL import Image, ImageFilter
import numpy as np
import os
import re

# Set the intensity and radius_factor here
intensity = 1.28
radius_factor = 7.8

# Mode control variable: 'RGB' or 'L' (for grayscale)
mode = 'RGB'  # Change to 'L' for grayscale processing

def apply_vignette(img, intensity, radius_factor, mode):
    if mode == 'L':
        img = img.convert("L")

    # Create a radial gradient mask
    gradient = Image.new("L", img.size, color=0xFF)
    for y in range(img.size[1]):
        for x in range(img.size[0]):
            # Calculate the distance to the center
            distance = np.sqrt((x - img.size[0]/2)**2 + (y - img.size[1]/2)**2)
            # Normalize distance to range 0 to 1
            normalized_distance = distance / (np.sqrt(2) * img.size[0]/2)
            # Calculate gradient value within the range 0 to 255
            gradient_value = int(255 * (1 - normalized_distance * intensity))
            gradient.putpixel((x, y), gradient_value)

    # Blur the gradient to create a smooth transition
    gradient = gradient.filter(ImageFilter.GaussianBlur(radius=int(img.size[0]/radius_factor)))

    # Apply the gradient as a mask to create the vignette effect
    if mode == 'RGB':
        img_with_vignette = Image.composite(img, Image.new("RGB", img.size, (0, 0, 0)), gradient)
    else:  # mode is 'L'
        img_with_vignette = Image.composite(img, Image.new("L", img.size, 0), gradient)

    return img_with_vignette

# Directory containing the images
directory = "./datasets"  # Replace with the path to your directory

# Process each file
for filename in os.listdir(directory):
    if re.match(r"\d{5}\.b\.jpg", filename):
        # Define the processed filename
        processed_filename = filename.replace(".b.jpg", f".b.vignette_{mode}.jpg")
        
        # Check if the processed file already exists
        if os.path.exists(os.path.join(directory, processed_filename)):
            print(f"Skipped: {processed_filename} (already processed)")
            continue  # Skip processing if the file exists
        
        # Load image
        img_path = os.path.join(directory, filename)
        with Image.open(img_path) as img:
            # Apply vignette
            vignetted_img = apply_vignette(img, intensity, radius_factor, mode)

            # Save the vignetted image
            save_path = os.path.join(directory, processed_filename)
            vignetted_img.save(save_path)
            print(f"Processed and saved: {save_path}")
