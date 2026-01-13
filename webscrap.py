import os
import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from urllib.parse import urlparse, unquote

# Set up the WebDriver
driver = webdriver.Chrome()

search_query = "dogs"

# Navigate to Google Images
url = f"https://www.google.com/search?hl=en&tbm=isch&q={search_query}"

# Navigate to the website
driver.get(url)

# Wait for the page to load
time.sleep(5)  # Adjust the sleep time as needed


# Create a directory to save the images
os.makedirs("downloaded_images", exist_ok=True)

# Find all image elements
images = driver.find_elements(By.TAG_NAME, "img")

# Helper function to get image file extension from URL
def get_image_extension(url):
    parsed_url = urlparse(url)
    path = unquote(parsed_url.path)
    extension = os.path.splitext(path)[1]
    return extension if extension else ".jpg"  # Default to .jpg if no extension is found

# Loop through each image element
for index, img in enumerate(images):
    src = img.get_attribute("src")
    if src:
        try:
            # Download the image
            response = requests.get(src)
            if response.status_code == 200:
                # Determine the image file extension
                extension = get_image_extension(src)
                
                # Save the image
                image_path = os.path.join("downloaded_images", f"image_{index}{extension}")
                with open(image_path, "wb") as file:
                    file.write(response.content)
                print(f"downlaoded {index} images")
            else:
                print(f"Failed to download {src} with status code {response.status_code}")
        except Exception as e:
            print(f"Error downloading {src}: {e}")

        # Add a delay between downloads

# Close the browser
driver.quit()
