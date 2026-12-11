from collections import defaultdict
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_freq = defaultdict(int)
        l = 0
        res = 0

        for r in range(len(s)):
            c = s[r]
            char_freq[c] += 1
            while char_freq[c] > 1:
                char_freq[s[l]] -= 1
                l += 1
            res = max(res,r - l + 1)

        return res




        