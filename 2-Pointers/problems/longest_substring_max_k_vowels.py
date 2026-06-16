# Pattern : 2 Pointers / Sliding Window
# TC      : O(N)
# SC      : O(1)
# Gotcha  : shrink with while, not if

import sys
input = sys.stdin.readline

VOWELS = set('aeiou')

t = int(input())
for _ in range(t):
    k = int(input())
    s = input().strip()
    
    left = 0
    vowel_count = 0
    ans = 0
    
    for right in range(len(s)):
        if s[right] in VOWELS:
            vowel_count += 1
        
        while vowel_count > k:          # shrink until valid
            if s[left] in VOWELS:
                vowel_count -= 1
            left += 1
        
        ans = max(ans, right - left + 1)
    
    print(ans)