import os
from PIL import Image

def convert_images_to_grayscale(source_folder, target_folder):
    if not os.path.exists(target_folder):
        os.makedirs(target_folder)

    for file_name in os.listdir(source_folder):
        # Check if the file is an image
        if file_name.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff')):
            print(f"Processing file: {file_name}")  # Print the current file being processed
            file_path = os.path.join(source_folder, file_name)

            # Change 'RGB' to 'Gray' in the filename
            target_file_name = file_name.replace('RGB', 'Gray')

            with Image.open(file_path) as img:
                # Convert the image to grayscale
                grayscale_img = img.convert('L')
                # Save the grayscale image with the modified filename to the target folder
                grayscale_img.save(os.path.join(target_folder, target_file_name))

# Example usage:
src_dir = './datasets/RGB_128'
target_dir = './datasets/Gray_128'
convert_images_to_grayscale(src_dir, target_dir)
