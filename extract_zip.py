import zipfile
import os

zip_file = "VUVL_dockets_Nov25_Oct26.zip"
extract_folder = "data/monthly"

os.makedirs(extract_folder, exist_ok=True)

with zipfile.ZipFile(zip_file, "r") as z:
    z.extractall(extract_folder)

print("ZIP extracted successfully!")
