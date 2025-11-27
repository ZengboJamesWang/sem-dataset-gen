import os
import matplotlib.pyplot as plt
from PIL import Image, ImageFilter

# Get the current directory
current_dir = os.getcwd()

# Set the input directory
input_dir = os.path.join(current_dir, 'datasets')

# Create a folder called 'datasets' if it doesn't exist
output_dir = os.path.join(current_dir, 'datasets')
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Get a list of files in the input directory with '.a.jpg' in their names
file_list = [filename for filename in os.listdir(input_dir) if '.a.jpg' in filename]

# Sort the file list alphabetically
file_list.sort()

# Set the maximum number of images to display
max_display_count = 10

# Iterate through all the files
for i, filename in enumerate(file_list):
    # Check if both the '.a.jpg' and '.b.jpg' files exist
    if os.path.exists(os.path.join(input_dir, filename.replace('.a.jpg', '.b.jpg'))):
        continue

    # Open the image file
    image_path = os.path.join(input_dir, filename)
    image = Image.open(image_path)

    # Apply Gaussian blur filter
    blurred_image = image.filter(ImageFilter.GaussianBlur(radius=10))

    # Display the current file being processed
    print(f"Processing file {i + 1}/{len(file_list)}: {filename}")

    # Show the figure for the first ten images
    if i < max_display_count:
        # Create a figure with two subplots
        fig, axes = plt.subplots(1, 2, figsize=(10, 5))

        # Display the original image
        axes[0].imshow(image)
        axes[0].set_title("Original Image")

        # Display the blurred image
        axes[1].imshow(blurred_image)
        axes[1].set_title("Blurred Image")

        # Remove the axis labels
        for ax in axes:
            ax.axis("off")

        # Adjust the spacing between subplots
        plt.tight_layout()
        
        # plt.show()
        plt.close(fig) # Explicitly close the figure to free memory

    # Save the blurred image with a modified filename
    output_filename = filename.replace('.a.jpg', '.b.jpg')
    output_path = os.path.join(output_dir, output_filename)
    blurred_image.save(output_path)
