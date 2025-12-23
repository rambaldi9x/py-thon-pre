import sys

with open("input.txt", "r") as fin, open("output.txt", "w") as fout :
    sys.stdin = fin
    sys.stdout = fout