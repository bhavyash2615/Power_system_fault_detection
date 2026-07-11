import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("IBM_API_KEY")
DEPLOYMENT_URL = os.getenv("DEPLOYMENT_URL")

def get_token():
    response = requests.post(
        "https://iam.cloud.ibm.com/identity/token",
        data={
            "apikey": API_KEY,
            "grant_type": "urn:ibm:params:oauth:grant-type:apikey"
        }
    )

    return response.json()["access_token"]


def predict(values):

    token = get_token()

    fields = [
        "Fault ID",
        "Fault Location (Latitude, Longitude)",
        "Voltage (V)",
        "Current (A)",
        "Power Load (MW)",
        "Temperature (°C)",
        "Wind Speed (km/h)",
        "Weather Condition",
        "Maintenance Status",
        "Component Health",
        "Duration of Fault (hrs)",
        "Down time (hrs)"
    ]

    payload = {
        "input_data": [
            {
                "fields": fields,
                "values": [values]
            }
        ]
    }

    headers = {
        "Authorization": "Bearer " + token,
        "Content-Type": "application/json"
    }

    response = requests.post(
        DEPLOYMENT_URL,
        json=payload,
        headers=headers
    )

    return response.json()