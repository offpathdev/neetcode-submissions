from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        store = defaultdict(int)
        for c1, c2 in zip(s, t):
            store[c1] += 1
            store[c2] -= 1
        return set(store.values()) == {0}
