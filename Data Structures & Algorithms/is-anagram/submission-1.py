class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import Counter
        set_s = Counter(s)
        set_t = Counter(t)
        if set_s != set_t:
            return False
        for i in set_s:
            if i not in set_t:
                return False
        return True
