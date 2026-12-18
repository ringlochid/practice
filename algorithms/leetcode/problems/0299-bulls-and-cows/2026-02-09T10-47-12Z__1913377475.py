class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        counter = Counter(c for c in secret)
        n = len(secret)
        resx, resy = 0, 0
        for i in range(n):
            if secret[i] == guess[i]:
                counter[secret[i]] -= 1
                resx += 1
        for i in range(n):
            if secret[i] == guess[i]:
                continue
            if counter[guess[i]] <= 0:
                continue
            resy += 1
            counter[guess[i]] -= 1
        return f"{resx}A{resy}B"