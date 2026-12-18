class Solution:
    def convertToBase7(self, num: int) -> str:
        if num == 0:
            return "0"
        res = ""
        neg = True if num < 0 else False
        num = abs(num)
        while num != 0:
            res = str(num % 7) +  res
            num = num // 7
        return "-" + res if neg else res
            
        