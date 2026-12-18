class Solution:
    def candy(self, ratings: List[int]) -> int:
        candylist = [1] * len(ratings)

        for i in range(1, len(ratings)):
            if ratings[i] > ratings[i - 1]:
                candylist[i] = candylist[i - 1] + 1

        for i in range(len(ratings) - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                candylist[i] = max(candylist[i + 1] + 1, candylist[i])

        return sum(candylist)

        