class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_freq = defaultdict(int)

        l = 0
        max_len = 0

        for r in range(len(s)):
            c = s[r]
            char_freq[c] += 1
            most_freq = max(char_freq.values())
            if r-l + 1 - most_freq <= k:
                max_len = max(r-l+1,max_len)

            while r-l + 1 - most_freq > k:
                char_freq[s[l]] -= 1
                l += 1
        return max_len
            

            


        