class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        char_to_index = {}
        maxlength = 0
        start = 0

        for i, c in enumerate(s):
            if c in char_to_index and char_to_index[c] >= start:
                start = char_to_index[c] + 1
            maxlength = max(maxlength, i - start + 1)
            char_to_index[c] = i
        return maxlength
