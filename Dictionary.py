import sys

with open('input.txt', 'r', encoding='utf-8') as fin:
    sys.stdin = fin
    t  = int(input())
    dict_t = {}
    while t > 0:
        s = input().split()
        if s[0] == 'add':
            dict_t[s[1]] = " ".join(s[2:])
        elif s[0] == 'find':
        
            # if s[1] in dict_t :
            print(dict_t.get(s[1], 'Not found'))
            # else:
                # print('Not found')
        t-=1