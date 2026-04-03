import requests 

class BasicHTTPClient:
    def __init__(self, baseURL : str):
        self.baseURL = baseURL
    
    def getCall(self, endpoint: str):
        try:
            resp = requests.get(f"{self.baseURL}/{endpoint}")
            resp.raise_for_status()
            return resp.json()
        except:
            return {}

