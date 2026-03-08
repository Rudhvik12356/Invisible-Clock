import os
folder_path = "openCV\JPG"

image_files = []

image_extensions = (".jpg", ".jpeg", ".png")

for filename in os.listdir(folder_path):
    if filename.lower().endswith(image_extensions):
        image_files.append(filename)
        
print(f"Total number of images found: {len(image_files)}")

print("Image files:", image_files)