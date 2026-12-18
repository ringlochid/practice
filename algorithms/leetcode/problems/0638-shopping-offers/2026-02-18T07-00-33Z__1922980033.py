
class Solution:
    def shoppingOffers(self, price: List[int], special: List[List[int]], needs: List[int]) -> int:
        n = len(price)
        SHIFT = 4
        MASK = (1 << SHIFT) - 1  # 0b1111

        def encode(counts: List[int]) -> int:
            """Pack counts[0..n-1] into an int, 4 bits per item."""
            m = 0
            for x in counts:
                m = (m << SHIFT) | x
            return m

        def get(m: int, i: int) -> int:
            """Get i-th item count (0-based) from packed mask."""
            shift = (n - 1 - i) * SHIFT
            return (m >> shift) & MASK

        def cost_of(m: int) -> int:
            """Buying remaining needs at unit price."""
            return sum(get(m, i) * price[i] for i in range(n))

        offers = []
        for sp in special:
            items, sp_cost = sp[:n], sp[n]

            if sum(items) == 0:
                continue
            if sp_cost >= sum(items[i] * price[i] for i in range(n)):
                continue

            offers.append((encode(items), sp_cost))

        def fits(rem: int, offer: int) -> bool:
            """Check rem[i] >= offer[i] for all i."""
            for i in range(n):
                if get(offer, i) > get(rem, i):
                    return False
            return True

        def apply(rem: int, offer: int) -> int:
            """Return new mask after taking offer once (nibble-wise subtraction)."""
            out = 0
            for i in range(n):
                out = (out << SHIFT) | (get(rem, i) - get(offer, i))
            return out

        start = encode(needs)

        @lru_cache(None)
        def dfs(rem: int) -> int:
            best = cost_of(rem)

            for offer_mask, offer_cost in offers:
                if fits(rem, offer_mask):
                    best = min(best, offer_cost + dfs(apply(rem, offer_mask)))

            return best

        return dfs(start)