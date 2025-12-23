import json

class BMI:
    def __init__(self, id, name, w, h):
        self.id = id
        self.name = name
        self.w = w
        self.h = h
        self.status = self.getStatus()
    
    def getStatus(self):
        bmi = self.w/(self.h**2)
        if bmi < 18.5:
            return 1
        elif 18.5 <= bmi <= 25:
            return 2
        elif 25 <= bmi < 30:
            return 3
        else: 
            return 4

with open('datas.json', 'r') as file:
    data = json.load(file)
    dict_data =  {i['id']:BMI(i['id'],i['name'],i['weight_kg'], i['height_m']) for i in  data}
    # print(dict_data)

    input() # cha lam gi

    arr = [int(i) for i in input().split()]
    for i in arr:
        result = dict_data.get(i)
        if result :
            print(f"{i} {result.status}")
        else :
            print(f"{i} NOT FOUND")