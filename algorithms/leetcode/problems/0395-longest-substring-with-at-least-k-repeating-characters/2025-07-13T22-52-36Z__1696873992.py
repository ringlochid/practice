class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        if len(s) < k:
            return 0
        
        counter = Counter(s)
        for mid in range(len(s)):
            if counter[s[mid]] < k:
                left = self.longestSubstring(s[:mid], k)
                right = self.longestSubstring(s[mid + 1:], k)
                return max(left, right)
        
        return len(s)