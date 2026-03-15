import requests
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

USERNAME = os.getenv("PIXELA_USERNAME")
TOKEN = os.getenv("PIXELA_TOKEN")
GRAPH_ID = "graph1"
PIXELA_ENDPOINT = "https://pixe.la/v1/users"

headers = {
    "X-USER-TOKEN": TOKEN
}

today = datetime.now().strftime("%Y%m%d")

def create_pixel(quantity):
    pixel_creation_endpoint = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs/{GRAPH_ID}"
    pixel_config = {
        "date": today,
        "quantity": str(quantity)
    }
    response = requests.post(url=pixel_creation_endpoint, json=pixel_config, headers=headers)
    return response.text

def update_pixel(quantity):
    pixel_update_endpoint = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs/{GRAPH_ID}/{today}"
    pixel_update_config = {
        "quantity": str(quantity)
    }
    response = requests.put(url=pixel_update_endpoint, json=pixel_update_config, headers=headers)
    return response.text

print(create_pixel(quantity=10))