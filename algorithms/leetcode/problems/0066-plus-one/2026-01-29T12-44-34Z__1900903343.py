class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)
        carry_idx = n - 1
        done = False

        while not done:
            done = not digits[carry_idx] == 9
            if carry_idx == -1:
                return [1] + digits
            digits[carry_idx] = (1 + digits[carry_idx]) % 10
            carry_idx -= 1
        return digits
