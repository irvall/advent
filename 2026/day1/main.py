from collections import defaultdict
import sys

use_test = len(sys.argv) > 1
file_name = "input.txt" if not use_test else "test.txt"
nums = [int(_.rstrip()) for _ in open(file_name, "r")]

"""
838
431
335
521
410
802
598
171
638
513
379
376
78
"""

common = defaultdict(int)

for n in nums:
    common[n] += 1

top = [x for (x,y) in sorted(list(common.items()), key=lambda x:x[1], reverse=True)]
ans = 1
for v in top[-3:]:
    ans *= v
print(ans)