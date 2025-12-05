import requests

class APIClient:
    def __init__(self, base_url="MOCK URL HERE :)"):
        self.base_url = base_url.rstrip("/")

    def get(self, path, **kwargs):
        return requests.get(self.base_url + path, **kwargs)

    def post(self, path, json=None, **kwargs):
        return requests.post(self.base_url + path, json=json, **kwargs)
