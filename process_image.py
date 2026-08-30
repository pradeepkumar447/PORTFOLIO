import os
import shutil
from PIL import Image

src_image = r"C:\Users\ASUS\.gemini\antigravity-ide\brain\ab90ea0d-dd80-4d00-847b-bdfea3adc17a\.user_uploaded\media_1787849895599.jpg"
target_dir = r"c:\Users\ASUS\Desktop\pradeep kumar\assets\images"
os.makedirs(target_dir, exist_ok=True)

# Copy original high-res photo
dest_original = os.path.join(target_dir, "pradeep-profile.jpg")
shutil.copy2(src_image, dest_original)
print(f"Copied original to {dest_original}")

# Check image properties
with Image.open(dest_original) as img:
    print(f"Image format: {img.format}, size: {img.size}, mode: {img.mode}")

