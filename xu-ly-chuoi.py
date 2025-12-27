
import sys


def cal(s:str):
    count = 0
    for i in s:
        # if 'a' <= i <= 'z' or 'A' <= i <= 'Z':
        if i.isalpha():
            count += 1
    return count


with open('input.txt', 'r') as fin:
    sys.stdin = fin
    t = int(input())

    while t > 0:
        s = input()
        arr = []
        for i in s.split():
            count = cal(i)
            if count != 0:
                arr.append(count) 

        if len(arr) == 0:
            print()
        else:
            print(*arr)
        t-=1