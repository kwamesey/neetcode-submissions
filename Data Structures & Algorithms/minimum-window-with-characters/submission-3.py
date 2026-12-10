class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "": return ""
        tar = Counter(t)
        cur = defaultdict(int)
        min_len = float('inf')
        l=0
        have,need = 0,len(t)
        res = []

        for r in range(len(s)):
            c = s[r]
            cur[c] += 1
            
            if c in tar and cur[c] <= tar[c]:
                have += 1
            
            while have == need:
                if r - l + 1 < min_len:
                    res = [l,r]
                    min_len = r - l + 1

                cur[s[l]] -= 1
                if s[l] in tar and cur[s[l]] < tar[s[l]]:
                    have -= 1
                l += 1

        return s[res[0]:res[1]+1] if min_len != float('inf') else ""
