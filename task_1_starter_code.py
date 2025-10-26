import os
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

INPUT_DIR = "input_images"
OUTPUT_PDF = "output.pdf"
PAGE_SIZE = A4  # width, height in points (1 pt = 1/72 inch) 

def preprocess_image(image_path: str):
    """This function should do all preprocessing of the images 

    Args:
        image_path (str): The Input path of the image

    Returns:
        _type_: The preprocessed image
    """
    # Remove transparent background and crop to visible area or any other preprocessing steps

    image = Image.open(image_path).convert("RGBA")

    # --- Remove transparent background ---
    background = Image.new("RGBA", image.size, (255, 255, 255, 255))
    image = Image.alpha_composite(background, image)

    # Convert to RGB (for PDF compatibility)
    image = image.convert("RGB")

    # --- Crop to visible (non-white) area ---
    bbox = image.getbbox()
    if bbox:
        image = image.crop(bbox)

    # --- Resize to fit within A4 page while preserving aspect ratio ---
    image.thumbnail((PAGE_SIZE[0], PAGE_SIZE[1]))

    return image


def compress_images(input_image_path: str, output_image_path: str, compression_level: int=5):
    """This function should compress the images to make the PDF size as minimum 

    Args:
        input_image_path (str): The path of the input image
        output_image_path (str): The path to save the compressed image
        compression_level (int) default 5: The compression level Ex: 0-9 where 0 is no compression and 9 is maximum compression

    Returns:
        _type_: The path of the compressed image
    """
    # Compress image by adjusting quality level
    image = Image.open(input_image_path).convert("RGB")
    quality = 95 - (compression_level * 10)  # Higher compression_level = lower quality
    image.save(output_image_path, "JPEG", optimize=True, quality=max(10, quality))
    return output_image_path


def generate_pdf(input_dir: str, output_pdf_path : str, page_size):
    """This is the main function to generate the PDF

    Args:
        input_dir (str): The input directory containing the images
        output_pdf_path (str): The path to save the generated PDF
        page_size (_type_): The page size of the PDF (A4, Letter, etc.)
    """

    c = canvas.Canvas(output_pdf_path, pagesize=page_size)
    width, height = page_size

    # Get all image files from folder
    image_files = [f for f in os.listdir(input_dir) if f.lower().endswith((".png", ".jpg", ".jpeg"))]
    image_files.sort()

    for filename in image_files:
        image_path = os.path.join(input_dir, filename)
        image = preprocess_image(image_path)

        # Save temporary compressed image
        temp_path = os.path.join(input_dir, "temp_" + filename)
        image.save(temp_path)

        compressed_path = compress_images(temp_path, temp_path)

        # Get size to center on PDF
        img_width, img_height = image.size
        x = (width - img_width) / 2
        y = (height - img_height) / 2

        # Add image to PDF page
        c.drawImage(compressed_path, x, y, width=img_width, height=img_height)
        c.showPage()

        # Remove temp file
        os.remove(temp_path)

    c.save()
    print(f"PDF generated successfully: {output_pdf_path}")


if __name__ == "__main__":
    if not os.path.exists(INPUT_DIR):
        print(f"Folder '{INPUT_DIR}' not found! Please create it and add some images.")
    else:
        generate_pdf(INPUT_DIR, OUTPUT_PDF, PAGE_SIZE)
