import requests
import os

# Create test_images directory if it doesn't exist
os.makedirs('test_images', exist_ok=True)

# Image URLs and their corresponding filenames
image_urls = {
    'sample_good.jpg': 'https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=400&h=400&fit=crop',
    'sample_small.jpg': 'https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=100&h=100&fit=crop',
    'sample_blurry.jpg': 'https://images.unsplash.com/photo-1517841905240-472988babdf9?w=400&h=400&fit=crop&blur=5',
    'sample_dark.jpg': 'https://images.unsplash.com/photo-1567532939604-b6b5b0db2604?w=400&h=400&fit=crop&brightness=-50'
}

def download_images():
    print("Downloading test images...")
    
    for filename, url in image_urls.items():
        try:
            print(f"Downloading {filename}...")
            response = requests.get(url, stream=True)
            response.raise_for_status()
            
            filepath = os.path.join('test_images', filename)
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            print(f"✓ Successfully downloaded {filename}")
            
        except Exception as e:
            print(f"✗ Failed to download {filename}: {e}")

if __name__ == "__main__":
    download_images()
