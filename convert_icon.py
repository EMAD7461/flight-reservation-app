from PIL import Image
import os

# File name of your PNG
png_file = "logo.png"
ico_file = "icon.ico"

# Check if PNG exists
if not os.path.exists(png_file):
    print(f"❌ PNG file not found: {png_file}")
else:
    # Open the PNG
    img = Image.open(png_file)

    # Convert to RGBA to be safe
    img = img.convert("RGBA")

    # Save as ICO (multiple sizes for Windows compatibility)
    img.save(ico_file, format="ICO", sizes=[(16,16), (32,32), (48,48), (64,64), (128,128), (256,256)])
    print(f"✅ {ico_file} created successfully!")
