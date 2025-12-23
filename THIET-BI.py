import json

class Device:
    def __init__(self, id, nhiet_do, do_am, anh_sang):
        self.id = id
        self.nhiet_do = nhiet_do
        self.do_am = do_am
        self.anh_sang = anh_sang

    def print(self, nhiet, do, anh) :
        return f"{self.id} {nhiet - self.nhiet_do:.1f} {do - self.do_am:.1f} {anh - self.anh_sang:.1f}"

with open('datas.json', 'r') as file:


    datas = json.load(file)
    listData = [Device(i['id'],i['nhiet_do'], i['do_am'],i['anh_sang']) for i in datas.get('devices')]
    
    t = int(input())
    while t > 0:
        arr = [float(i) for i in input().split()]

        for obj in listData:
            print(obj.print(arr[0], arr[1], arr[2]))
        t-= 1