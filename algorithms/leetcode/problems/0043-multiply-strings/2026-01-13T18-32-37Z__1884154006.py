class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        n = len(num1)
        m = len(num2)
        res = ['0'] * (n + m + 1)
        rev_num1 = num1[::-1]
        rev_num2 = num2[::-1]

        def addToList(idx, val):
            curr = int(res[idx]) + val
            if curr >= 10:
                res[idx] = str(curr%10)
                addToList(idx+1, curr//10)
            else:
                res[idx] = str(curr)

        for i in range(n):
            for j in range(m):
                curr_res = int(rev_num1[i]) * int(rev_num2[j])
                addToList(i + j, curr_res)
        while res[-1] == '0':
            res.pop()

        return ''.join(res[::-1])
            
        