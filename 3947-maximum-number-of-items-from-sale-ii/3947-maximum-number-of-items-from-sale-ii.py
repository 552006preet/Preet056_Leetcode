
from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        freq = [0] * (n + 1)
        min_price = float('inf')

        for factor, price in items:
            freq[factor] += 1
            min_price = min(min_price, price)

        # Count how many item types each factor can unlock
        gain = [0] * (n + 1)

        for f in range(1, n + 1):
            for j in range(f, n + 1, f):
                gain[f] += freq[j]

        # Collect profitable double-value purchases
        candidates = []

        for factor, price in items:
            free_items = gain[factor] - 1

            if free_items > 0 and price < 2 * min_price:
                candidates.append((price, free_items))

        candidates.sort()

        ans = 0

        # Buy the cheapest double-value units first
        for price, count in candidates:
            take = min(count, budget // price)

            ans += take * 2
            budget -= take * price

        # Spend remaining budget on the cheapest item
        ans += budget // min_price

        return ans
