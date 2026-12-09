from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        perm = Counter(s1)
        cur = Counter(s2[:k])

        if perm == cur:
            return True
        
        for i in range(len(s2) - k):
            lead = s2[i+k]
            trail = s2[i]

            cur[trail] -= 1
            if cur[trail] == 0:
                del cur[trail]
            cur[lead] += 1
        
            if perm == cur:
                return True
        return False

        