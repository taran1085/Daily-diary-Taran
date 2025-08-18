import os
from PIL import Image

image_dir = "images"
output_dir = "images_converted"
os.makedirs(output_dir, exist_ok=True)

for filename in os.listdir(image_dir):
    filepath = os.path.join(image_dir, filename)

    # Remove repeated ".jpg" or other duplicate extensions
    name, ext = os.path.splitext(filename)
    while name.lower().endswith('.jpg') or name.lower().endswith('.jpeg'):
        name = os.path.splitext(name)[0]

    if ext.lower() in ['.jpeg', '.jpg', '.jfif', '.webp', '.png']:
        try:
            img = Image.open(filepath).convert("RGB")
            new_filename = f"{name}.jpg"
            new_path = os.path.join(output_dir, new_filename)
            img.save(new_path, "JPEG")
            print(f"Converted: {filename} → {new_filename}")
        except Exception as e:
            print(f"Failed to convert {filename}: {e}")
