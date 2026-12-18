class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        all_letters = set(s)
        max_length = 0

        for letter in all_letters:
            start = 0
            count = 0

            for end in range(len(s)):
                if s[end] == letter:
                    count += 1

                while end + 1 - start - count > k:
                    if s[start] == letter:
                        count -= 1
                    start += 1
                max_length = max(max_length, end + 1 - start)

        return max_length