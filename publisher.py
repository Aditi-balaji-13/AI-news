import requests
from dotenv import load_dotenv
import os

load_dotenv()

WORDPRESS_URL = os.getenv("WORDPRESS_URL")
WORDPRESS_USERNAME = os.getenv("WORDPRESS_USERNAME")
WORDPRESS_PASSWORD = os.getenv("WORDPRESS_PASSWORD")

def publish_to_wordpress(title, content):
    data = {
        "title": title,
        "content": content,
        "status": "publish"
    }
    response = requests.post(
        WORDPRESS_URL,
        json=data,
        auth=(WORDPRESS_USERNAME, WORDPRESS_PASSWORD)
    )
    return response.status_code == 201