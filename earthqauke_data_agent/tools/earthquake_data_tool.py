from services.earthquake_service import EarthQuakeService

es = EarthQuakeService()

def getEarthquakesInfo(startDate: str, endDate: str, minimumMagniture : float):
    print("Calling tool getEarthquakesInfo for {startDate} to {endData} with magnitude {minimumMagnitude}")
    data = es.getEarthquakesInfo(startDate= startDate, endDate=endDate, minMagnitude=minimumMagniture)
    print("Got result for toll getEarthquakesInfo", data)
    return data 

