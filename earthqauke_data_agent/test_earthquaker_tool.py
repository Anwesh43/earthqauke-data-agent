from tools.earthquake_data_tool import getEarthquakesInfo
import time 

info = getEarthquakesInfo("2014-09-15", "2017-02-01", 7.5)

print("___INFO____")
time.sleep(2)
print(info)

