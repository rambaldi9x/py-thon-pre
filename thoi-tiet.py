import json

class City:
    def __init__(self, city, temp, hum, wind, condition):
        self.city = city
        self.temp = temp
        self.hum = hum
        self.wind = wind
        self.condition = condition


with open('datas.json', 'r') as file:

    w = int(input())
    data = [ City(i['city'], i['temperature_celsius'], i['humidity_percent'], i['wind_kmh'], i['condition']) for i in json.load(file)]
    if data :
        arr = []
        city_max_temp = max(data, key=lambda x: x.temp).city
        city_min_hum = min(data, key=lambda x: x.hum).city
        arr.append(city_max_temp)
        arr.append(city_min_hum)
        arr2 = sorted(
            [obj for obj in data if obj.wind > w],
            key=lambda x: x.wind,
            reverse=True
        )
        if arr2:
            for i in arr2:
                arr.append(i.city)
        else:
            arr.append('None')
        print(*arr, sep="\n",end="\n")