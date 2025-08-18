import os
from PIL import Image

image_folder = "images"  
valid_extensions = ('.jpg', '.jpeg', '.png', '.webp', '.jfif')

for filename in os.listdir(image_folder):
    filepath = os.path.join(image_folder, filename)

    if not filename.lower().endswith(valid_extensions):
        continue

    try:
        with Image.open(filepath) as img:
            rgb_img = img.convert("RGB")  

            # Clean filename (remove multiple extensions like .jpg.jpg)
            base_name = os.path.splitext(filename)[0]
            base_name = base_name.replace(".jpg", "").replace(".jpeg", "").replace(".jfif", "").replace(".webp", "").replace(".png", "")
            new_filename = base_name.strip() + ".jpg"
            new_path = os.path.join(image_folder, new_filename)

            rgb_img.save(new_path, "JPEG")
            if filepath != new_path:
                os.remove(filepath)

            print(f"Converted: {filename} -> {new_filename}")

    except Exception as e:
        print(f"Failed to convert {filename}: {e}")
