import os
from PIL import Image

resize_to = 128
mode='RGB'
grayscale = False

# Set the input and output folder paths
input_folder = 'datasets'
output_folder = os.path.join(input_folder, f'{mode}_{resize_to}')

# Create the output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# List of file extensions to process
# extensions = ['.a.jpg', '.b.jpg','*.b.vignette_RGB.jpg']
extensions = ['.b.vignette_RGB.jpg']

# Iterate over each file extension
for ext in extensions:
    # Load files with the current extension from the input folder
    file_list = [filename for filename in os.listdir(input_folder) if filename.endswith(ext)]

    # Iterate over each file and reduce the file size
    for filename in file_list:
        # Load the image
        image_path = os.path.join(input_folder, filename)
        image = Image.open(image_path)

        # Resize the image to 128x128
        resized_image = image.resize((resize_to, resize_to))

        # Convert the image to grayscale
        if grayscale:
            resized_image = resized_image.convert('L')

        # Save the grayscale image with reduced file size
        output_path = os.path.join(output_folder, filename)
        resized_image.save(output_path, optimize=True, quality=80)  # Adjust quality as per your requirement

        # Display the current processing filename
        print(f"Processing: {filename}")
