from PIL import Image

def check_image_mode(image_path):
    try:
        with Image.open(image_path) as img:
            mode = img.mode
            if mode == 'RGB':
                channels = 3
            elif mode == 'RGBA':
                channels = 4
            elif mode == 'L':
                channels = 1
            else:
                # For other modes, this method might not be accurate but gives a basic idea
                channels = len(img.getbands())
            
            print(f"The image {image_path} is in {mode} mode with {channels} channel(s).")
    except IOError:
        print(f"Error in opening the image file {image_path}. Make sure the file path is correct.")

# Replace with the path of your image
image_path = "vignetting/trainB_Gray/frame_0000.jpg"
check_image_mode(image_path)
