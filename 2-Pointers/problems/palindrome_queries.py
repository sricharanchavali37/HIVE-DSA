# Pattern : 2 Pointers (meet in middle on substring)
# TC      : O(N + Q)  with precomputation
# SC      : O(N)
# Gotcha  : build reverse string, compare hashes

import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    rev = s[::-1]                       # reverse once, reuse for all queries
    
    q = int(input())
    for _ in range(q):
        i, j = map(int, input().split())
        sub = s[i:j+1]
        print("Yes" if sub == sub[::-1] else "No")