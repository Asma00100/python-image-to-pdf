# Learn Basics Take-Home Task: Image Packing on PDF

## Task Overview
This project implements a Python program that arranges a set of images of random sizes and shapes into a PDF. 
The goal was to minimize the total space used while preserving each image's original aspect ratio.

The work demonstrates understanding of:
- Rectangle packing algorithms
- Image processing
- PDF generation
- Efficient code design

## Getting Started
The repository was cloned and set up locally. A virtual environment was created, and dependencies from `requirements.txt` were installed. Sample images were generated using `sample_data_generation.py` to test the program.

## Implementation Details
- Images are read from the `input_images/` folder.  
- Preprocessing of images includes:
  - Removing transparent backgrounds (optional)
  - Cropping images to the bounding box of the visible area
  - Preserving the original aspect ratio
- Images are packed optimally into pages of a PDF:
  - Pages are of fixed size (A4 by default)
  - Wasted space is minimized
- A PDF (`output.pdf`) is generated with all images properly packed.

## How to Run
1. Ensure that images are present in the `input_images/` folder.  
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
