from services.basic_http_client import BasicHTTPClient
import os 
from dotenv import load_dotenv 
from datetime import datetime 

load_dotenv()

class EarthQuakeService:
    def __init__(self):
        self.client = BasicHTTPClient(os.environ["EARTHQUAKE_API_URL"])
    
    def getEarthquakesInfo(self, startDate : str, endDate: str, minMagnitude : float):
        data = self.client.getCall(f"event/1/query?format=geojson&starttime={startDate}&endtime={endDate}&minmagnitude={minMagnitude}")
        if not("metadata" in data and "features" in data):
            return {
                "status": "error",
                "message": "not able to find any data as per user query"
            }
        earthquakes = []
        count = data["metadata"]["count"]
        features = data["features"]
        for feature in features:
            earthquake = {}
            if not("properties" in feature):
                continue
            properties = feature["properties"]
            earthquake["magnitude"] = properties["mag"]
            earthquake["place"] = properties["place"]
            time = properties["time"] / 1000 
            earthquake["time"] = datetime.fromtimestamp(time)
            earthquake["alert"] = properties["alert"]
            earthquakes.append(earthquake)
        return {
            "count": count, 
            "details": earthquakes
        }