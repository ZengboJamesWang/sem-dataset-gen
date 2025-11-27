# SEM Dataset Generator

**Generates synthetic training datasets for microsphere nanoscopy by sampling sub-images from a single large SEM micrograph and applying optical simulation filters.**

This project provides a Python pipeline to create diverse synthetic SEM training data from high-resolution source imagery. It automates patch extraction, rotation sampling, Gaussian blur, vignetting, and resizing to simulate optical microscope characteristics for Deep Learning applications.

## Features

*   **Patch Extraction**: Samples sub-images from a large source SEM image.
*   **Data Augmentation**: Applies rotation (0-360 degrees) to increase dataset diversity.
*   **Optical Simulation**:
    *   **Gaussian Blur**: Simulates optical resolution limits.
    *   **Vignetting**: Simulates optical fall-off.
*   **Automated Pipeline**: A single script runs the entire generation process.

## Directory Structure

```
sem-dataset-gen/
├── datasets/           # Output directory for all generated images
├── sampling.py         # Extracts patches from source image
├── gaussianBlur.py     # Applies Gaussian blur to patches
├── vignetting.py       # Applies vignette effect
├── reducesize.py       # Resizes images (e.g., to 128x128)
├── RGB_to_Gray.py      # Converts images to grayscale
├── run_pipeline.py     # Master script to run the full pipeline
├── README.md           # Project documentation
└── requirements.txt    # (Optional) List of dependencies
```

## Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/ZengboJamesWang/sem-dataset-gen.git
    cd sem-dataset-gen
    ```

2.  **Set up the environment**:
    It is recommended to use Conda to manage the environment.

    **Option 1: Using Conda (Recommended)**
    ```bash
    # Create a new conda environment with Python 3.9
    conda create -n sem_env python=3.9
    
    # Activate the environment
    conda activate sem_env
    
    # Install dependencies
    pip install -r requirements.txt
    ```

    **Option 2: Manual Installation**
    If you prefer to install packages manually:
    ```bash
    conda create -n sem_env python=3.9
    conda activate sem_env
    pip install numpy opencv-python matplotlib Pillow
    ```

## Testing

To run a quick test of the pipeline with a smaller dataset (20 samples), use the test script:

```bash
python test_pipeline.py
```

This is useful for verifying that the environment and dependencies are set up correctly without generating the full dataset.

## Usage

To generate the dataset, simply run the pipeline script:

```bash
python run_pipeline.py
```

This will execute the following steps in order:
1.  **Sampling**: Generates patches in `datasets/`.
2.  **Blurring**: Creates `.b.jpg` (blurred) versions.
3.  **Vignetting**: Creates `.b.vignette_RGB.jpg` versions.
4.  **Resizing**: Creates resized versions in `datasets/RGB_128/`.
5.  **Grayscale**: Converts resized images to grayscale in `datasets/Gray_128/`.

## License

[MIT License](LICENSE)
