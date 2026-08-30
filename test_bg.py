import numpy as np
from PIL import Image, ImageFilter

img_path = r"c:\Users\ASUS\Desktop\pradeep kumar\assets\images\pradeep-profile.jpg"
img = Image.open(img_path).convert("RGBA")
arr = np.array(img, dtype=np.float32)

r, g, b, a = arr[:,:,0], arr[:,:,1], arr[:,:,2], arr[:,:,3]

# Check corners and background
print("Top-left color:", arr[10, 10, :3])
print("Top-right color:", arr[10, -10, :3])
print("Top-center color:", arr[10, 512, :3])
print("Left-mid color:", arr[512, 10, :3])

# The background is solid white (255, 255, 255) with slight noise or compression artifacts (e.g. > 240)
# Let's inspect histogram of whites
white_dist = np.sqrt((255 - r)**2 + (255 - g)**2 + (255 - b)**2)
print("White dist min:", np.min(white_dist), "mean:", np.mean(white_dist))
print("Pixels with white_dist < 15:", np.sum(white_dist < 15))
print("Pixels with white_dist < 30:", np.sum(white_dist < 30))

