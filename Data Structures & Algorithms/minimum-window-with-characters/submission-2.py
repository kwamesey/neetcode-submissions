from collections import Counter, defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "": return ""
        tar,cur = Counter(t),defaultdict(int)
        for key in cur:
            cur[key] = 0

        have, need = 0, len(tar)
        l,res,min_len = 0,[], float('inf')

        
        for r in range(len(s)):
            cur[s[r]] += 1
            
            if s[r] in tar and cur[s[r]] == tar[s[r]]:
                have += 1

            while have == need :
                if r -l + 1 < min_len:
                    res = [l,r]
                    min_len = r -l+1
                cur[s[l]] -= 1

                if s[l] in tar and cur[s[l]] < tar[s[l]]:
                    have -= 1
                l += 1
            
        
        return s[res[0]:res[1]+1] if res != [] else ""

            
            







            


        