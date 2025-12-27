import sys

class SV:
    def __init__(self, id, name, toan, ly, hoa, khoa, lop):
        self.id = id
        self.name = name
        self.toan = float(toan)
        self.ly = float(ly)
        self.hoa = float(hoa)
        self.khoa = int(khoa)
        self.lop = lop
        self.total = self.toan + self.ly + self.hoa

    def print(self) :
        return f"{self.id} {self.name} {self.total:.2f} {self.lop} {self.khoa}"

with open('input.txt', 'r') as fin:
    sys.stdin = fin
    T  = int(input())

    for t in range(1,T+1):
        n = int(input())

        arr = []
        while n > 0:
            s = input().split()
            id,lop,khoa,hoa, ly, toan, name = s[0], s[-1], s[-2],s[-3], s[-4], s[-5]," ".join(s[1:-5])
            arr.append(SV(id,name,toan,ly,hoa,khoa,lop))
            n-=1
        arr.sort(key=lambda x: (-x.total, x.id))
        print(f"Case #{t}:")
        for i in arr:
            print(i.print())