class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        letter_count = defaultdict(int)
        res = 0
        for r in range(len(s)):
            letter_count[s[r]] += 1
            while letter_count[s[r]] > 1:
                letter_count[s[l]] -= 1
                l += 1
            res = max(res,r - l + 1)

        return res
            

        