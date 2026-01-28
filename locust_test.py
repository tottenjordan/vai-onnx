
import json
import requests
import subprocess
import google.auth
import google.auth.transport.requests

from locust import HttpUser, task, between
from google.cloud import storage

import warnings
warnings.filterwarnings('ignore')

class VertexAIPredict(HttpUser):
    wait_time = between(1, 3)

    host = "https://us-central1-aiplatform.googleapis.com"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.project_id = "hybrid-vertex"
        self.location = "us-central1"
        self.endpoint_id = "3384629942317744128"
        self.access_token = self.get_token()

    def get_token(self):
        try:
            token = subprocess.check_output(['gcloud', 'auth', 'print-access-token']).decode('utf-8').strip()
            return token
        except subprocess.CalledProcessError:
            print("Error getting access token. Make sure gcloud is configured.")
            return None


    @task
    def predict_endpoint(self):

        credentials, project_id = google.auth.default()
        auth_req = google.auth.transport.requests.Request()
        credentials.refresh(auth_req)
        access_token = credentials.token

        with open("example_payload.json", "r") as json_file:
            data = json.load(json_file)
            path = f"/v1/projects/{self.project_id}/locations/{self.location}/endpoints/{self.endpoint_id}:predict"

            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {access_token}"
            }
            payload = {
                "instances": data["instances"],
            }


        with self.client.post(
            path,
            headers=headers,
            json=payload,
            verify=False,
            catch_response=True,
            name="/predict"
        ) as response:
            if response.status_code != 200:
                response.failure(f"Failed: {response.status_code}. Response Content: {response.text}") # Include response content
