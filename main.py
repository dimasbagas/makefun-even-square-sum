import sys
print(sum(x*x for x in map(int,sys.stdin.buffer.read().split()) if x%2==0))
