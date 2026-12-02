import sys
from collections import Counter

use_test = len(sys.argv) > 1
file_name = "input.txt" if not use_test else "test.txt"
lines = [_.rstrip() for _ in open(file_name, "r")]

"""
byoobryorrbbvorbrvryvrvyvbbobbbbvborybyryyovborrbb
"""

pattern = 'roygbv'
P = Counter(lines[0])
PAT = dict(zip(pattern, range(len(pattern))))

def dist(cur, next):
    c, n = PAT[cur], PAT[next]
    if n > c:
        return n - c
    else:
        return (6 - c) + n
    
def get_next(current):
    if P[current] > 0:
        return 6, current
    best, next = 0, current
    for ch in pattern:
        if P[ch] == 0: continue
        d = dist(current, ch)
        if d > best:
            best, next = d, ch
    return best, next

current = 'r'
distance = 0
for _ in range(len(lines[0])):
    d, next = get_next(current)
    P[next] -= 1
    distance += d
    current = next
print(distance)
