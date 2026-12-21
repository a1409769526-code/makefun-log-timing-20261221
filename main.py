import sys,re
print(sum(map(int,re.findall(r'took=(\d+) ?ms',sys.stdin.read()))))
