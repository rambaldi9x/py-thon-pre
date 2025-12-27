
import sys

def cal(age) :
    if age < 4:
        return "FREE"
    elif age < 18:
        return 10
    elif age < 60:
        return 20
    else:
        return 15
with open('input.txt', 'r') as fin:
    sys.stdin = fin

    t = int(input())
    while t > 0:
        age = int(input())
        print(cal(age))
        t-=1