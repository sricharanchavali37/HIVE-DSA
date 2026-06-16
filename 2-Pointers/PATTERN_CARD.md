# PATTERN: 2 Pointers / Sliding Window

---

## RECOGNIZE WHEN
- Need longest / shortest **contiguous** subarray or substring
- Condition depends on content inside a window
- Brute force is O(N²), constraint pushes you to O(N)
- Keywords: "at most K", "exactly K", "longest", "shortest", "subarray", "substring"

## WHEN NOT TO USE
- Elements are non-contiguous (use hashmap / prefix sum instead)
- Need to compare two separate arrays (use two separate pointers)
- Order does not matter (use sorting / frequency count instead)

---

## CORE IDEA (one line)
Expand right freely. Shrink left only when window becomes invalid.

---

## TEMPLATE
```python
left = 0
state = 0          # whatever you are tracking (vowel count, sum, freq)
ans = 0

for right in range(len(arr)):
    # EXPAND: include arr[right] into window
    state += <contribution of arr[right]>

    # SHRINK: fix window if condition violated
    while <window is invalid>:
        state -= <contribution of arr[left]>
        left += 1

    # RECORD: window is valid here
    ans = max(ans, right - left + 1)
```

## VARIABLES MEAN
```
left   → start of current valid window
right  → end of current window (loop drives this)
state  → whatever property you are tracking inside window
ans    → best valid window size seen so far
```

---

## TRANSITION / CORE LOGIC
```
Expand  → add arr[right] to state
Shrink  → remove arr[left] from state, move left forward
Record  → window size = right - left + 1
```

---

## GOTCHAS
- Shrink with **while** not **if**
  (one shrink may not be enough to fix the window)
- Update **ans AFTER** the while loop, not inside it
- Window size formula is always: `right - left + 1`
- When K=0: no vowels allowed at all, still works with same template
- Strip input strings: `sys.stdin.readline().strip()`
  (else newline character gets counted as a character)

---

## COMPLEXITY
```
TC: O(N)   each element enters window once, exits window once
SC: O(1)   only left pointer, state counter, ans
```

---

## PROBLEMS

---

### Problem 1 — Longest Substring with Max K Vowels

#### UNDERSTAND
```
You have a string.
You can pick any continuous piece of it.
That piece must have at most K vowels.
Find the longest such piece.

Example:
K=1, S="abc"
"abc" has only 1 vowel (a) → allowed → length 3
Answer: 3
```

#### CONSTRAINT → APPROACH
```
N ≤ 10^4, T ≤ 100
Brute force O(N²) × 100 test cases = too slow
Need O(N) per test case → Sliding Window
```

#### STATE DESIGN
```
state = vowel_count inside current window
Expand: if s[right] is vowel → vowel_count += 1
Shrink: while vowel_count > K → remove s[left], left += 1
Record: ans = max(ans, right - left + 1)
```

#### DRY RUN
```
K=1, S="abc"

right=0 s[0]='a' vowels=1  window="a"    valid  ans=1
right=1 s[1]='b' vowels=1  window="ab"   valid  ans=2
right=2 s[2]='c' vowels=1  window="abc"  valid  ans=3

Answer: 3 matches expected 3 ✓
```

#### CODE
```python
import sys
t = int(sys.stdin.readline())
for _ in range(t):
    k = int(sys.stdin.readline())
    s = sys.stdin.readline().strip()
    left = 0
    vowels = 0
    ans = 0
    for right in range(len(s)):
        if s[right] in "aeiou":
            vowels += 1
        while vowels > k:              # shrink until valid
            if s[left] in "aeiou":
                vowels -= 1
            left += 1
        ans = max(ans, right - left + 1)
    print(ans)
```

#### BLIND SOLVE
```
[ ] Date: ___   Result: solved / needed hint
Hint needed (if any): ___
```

---

### Problem 2 — Palindrome Queries

#### UNDERSTAND
```
You have a string.
Multiple queries arrive, each giving (i, j).
For each query: is the substring from i to j a palindrome?

Example:
S = "smartmadam"
Query (6,8) → "ada" → reads same forwards and backwards → Yes
Query (1,7) → "martmad" → not same → No
```

#### CONSTRAINT → APPROACH
```
N ≤ 10^5, Q ≤ 10^5
Checking each query naively = O(N) per query = O(N×Q) = too slow
Need O(1) per query after O(N) precomputation
→ Precompute hash of string and reverse string
→ Compare hash of s[i:j+1] with hash of rev[n-1-j : n-i]
```

#### STATE DESIGN
```
Precompute: hash array of s, hash array of reverse of s
Query (i,j): palindrome if hash(s[i:j+1]) == hash(rev[n-1-j:n-i])
```

#### GOTCHA FOR THIS PROBLEM
```
Two pointer "meet in middle" works for single check O(N)
but for Q=10^5 queries you need hashing for O(1) per query
Simple s[i:j+1] == s[i:j+1][::-1] is O(N) per query = TLE on large input
```

#### CODE (simple version — passes partial constraints)
```python
import sys
input = sys.stdin.readline
t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    q = int(input())
    for _ in range(q):
        i, j = map(int, input().split())
        sub = s[i:j+1]
        print("Yes" if sub == sub[::-1] else "No")
```

#### CODE (optimised — O(1) per query using hashing)
```python
import sys
input = sys.stdin.readline

MOD = 1000000007
BASE = 31

def build_hash(s):
    n = len(s)
    h = [0] * (n + 1)
    p = [1] * (n + 1)
    for i in range(n):
        h[i+1] = (h[i] * BASE + ord(s[i]) - ord('a') + 1) % MOD
        p[i+1] = (p[i] * BASE) % MOD
    return h, p

def get_hash(h, p, l, r):        # hash of s[l:r+1]
    return (h[r+1] - h[l] * p[r-l+1]) % MOD

t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    rev = s[::-1]                 # reverse once, reuse for all queries
    hs, ps = build_hash(s)
    hr, pr = build_hash(rev)
    q = int(input())
    for _ in range(q):
        i, j = map(int, input().split())
        forward = get_hash(hs, ps, i, j)
        backward = get_hash(hr, pr, n-1-j, n-1-i)
        print("Yes" if forward == backward else "No")
```

#### BLIND SOLVE
```
[ ] Date: ___   Result: solved / needed hint
Hint needed (if any): ___
```

---

## PATTERN SUMMARY TABLE

| Problem | Core State | Shrink Condition | TC | SC |
|---------|-----------|-----------------|-----|-----|
| Max K Vowels | vowel count | vowels > K | O(N) | O(1) |
| Palindrome Queries | hash of window | — (no shrink) | O(N+Q) | O(N) |

---

## BEFORE EVERY NEW 2-POINTER PROBLEM ASK:
```
1. What am I tracking inside the window?  → that is your STATE
2. When is the window invalid?            → that is your SHRINK condition
3. What am I maximising or minimising?    → that is your RECORD line
```