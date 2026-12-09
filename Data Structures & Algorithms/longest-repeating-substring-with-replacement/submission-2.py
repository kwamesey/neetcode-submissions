from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        cur = defaultdict(int)
        l = 0
        res = 0
        for r in range(len(s)):
            cur[s[r]] += 1
            most_frq_char = max(cur.values())
            lent = r - l + 1
            rep = lent - most_frq_char
            if rep <= k:
                res = max(res,lent)
            
            while l < r and rep > k:
                cur[s[l]] -= 1
                l += 1
                rep = r-l + 1 - max(cur.values())
      
            

        return res

        
        