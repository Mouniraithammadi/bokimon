import csv
import requests
import os
from tqdm import tqdm 
def download_image(url, filename):
    response = requests.get(url)
    if response.status_code == 200:
        with open(filename, 'wb') as f:
            f.write(response.content)
        return True
    else:
        print(f"Failed to download image from {url}")
        return False

def main(csv_file):
    with open(csv_file, 'r', newline='') as file:
        reader = csv.DictReader(file)
        
        g_count = 1
        
        read2 = reader
        print(f"Downloading {str(sum([1 for i in read2]))} of images ...")
        for row in tqdm(reader):
            url = row['url']
            image_type = row['type']
            if url:
                image_filename = f"dh/images/{image_type}_{g_count}.jpg"
                download_image(url, image_filename)
                g_count += 1

if __name__ == "__main__":
    csv_file_path = "images.csv"  # Replace with the path to your CSV file
    main(csv_file_path)
