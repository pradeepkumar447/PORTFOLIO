import numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import binary_fill_holes, label

src = r"c:\Users\ASUS\Desktop\pradeep kumar\assets\images\pradeep-profile.jpg"
# Reload original from uploaded source
src_orig = r"C:\Users\ASUS\.gemini\antigravity-ide\brain\ab90ea0d-dd80-4d00-847b-bdfea3adc17a\.user_uploaded\media_1787849895599.jpg"
img = Image.open(src_orig).convert("RGB")
arr = np.array(img, dtype=np.float32)
H, W, _ = arr.shape

r, g, b = arr[:,:,0], arr[:,:,1], arr[:,:,2]

# The studio background is uniform high brightness (> 242)
is_bg_cand = (r > 240) & (g > 240) & (b > 240)

# Connected components from edges
labeled, num_features = label(is_bg_cand)
border_labels = set()
border_labels.update(labeled[0, :])
border_labels.update(labeled[-1, :])
border_labels.update(labeled[:, 0])
border_labels.update(labeled[:, -1])
border_labels.discard(0)

bg_mask = np.isin(labeled, list(border_labels))
subject_mask = ~bg_mask
filled_subject_mask = binary_fill_holes(subject_mask)

# Soft alpha matte
mask_float = filled_subject_mask.astype(np.float32)

# Edge softness
mask_img = Image.fromarray((mask_float * 255).astype(np.uint8))
mask_blurred = mask_img.filter(ImageFilter.GaussianBlur(radius=1.8))
mask_arr = np.array(mask_blurred, dtype=np.float32) / 255.0

# 1. Transparent PNG
rgba = np.dstack([arr, (mask_arr * 255).astype(np.uint8)]).astype(np.uint8)
img_rgba = Image.fromarray(rgba, "RGBA")
img_rgba.save(r"c:\Users\ASUS\Desktop\pradeep kumar\assets\images\pradeep-profile.png", "PNG", optimize=True)

# 2. Dark Navy Theme composited with subtle electric cyan/blue/purple back-ambient aura
# Grid coordinates
x = np.linspace(-1, 1, W)
y = np.linspace(-1, 1, H)
xx, yy = np.meshgrid(x, y)

# Subtle dual aura behind subject:
# Cyan glow on top-right, purple glow on top-left
cyan_glow = np.exp(-((xx - 0.25)**2 + (yy + 0.35)**2) / 0.55)
purple_glow = np.exp(-((xx + 0.35)**2 + (yy + 0.2)**2) / 0.6)
ambient_glow = np.exp(-(xx**2 + (yy + 0.2)**2) / 0.7)

# Background color base: Deep Obsidian / Cyber Navy #060913 (6, 9, 19)
bg_r = 6 + cyan_glow * 0 + purple_glow * 35 + ambient_glow * 12
bg_g = 9 + cyan_glow * 30 + purple_glow * 10 + ambient_glow * 20
bg_b = 19 + cyan_glow * 75 + purple_glow * 65 + ambient_glow * 60

bg_composite = np.dstack([bg_r, bg_g, bg_b])

# Composite subject onto background using soft alpha
m3 = mask_arr[:, :, np.newaxis]
final_rgb = arr * m3 + bg_composite * (1.0 - m3)
final_rgb = np.clip(final_rgb, 0, 255).astype(np.uint8)

final_img = Image.fromarray(final_rgb, "RGB")
final_img.save(r"c:\Users\ASUS\Desktop\pradeep kumar\assets\images\pradeep-profile.jpg", "JPEG", quality=98)
final_img.save(r"c:\Users\ASUS\Desktop\pradeep kumar\assets\images\pradeep-profile-darkbg.jpg", "JPEG", quality=98)

print("Generated refined profile assets successfully!")
