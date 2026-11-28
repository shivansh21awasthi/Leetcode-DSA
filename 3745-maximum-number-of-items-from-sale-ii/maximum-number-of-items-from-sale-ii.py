from collections import defaultdict
from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        cheapest = min(cost for _, cost in items)
        max_factor = max(factor for factor, _ in items)

        freq = [0] * (max_factor + 1)
        for factor, _ in items:
            freq[factor] += 1

        for d in range(1, max_factor + 1):
            if freq[d] > 0:
                multiple = 2 * d
                while multiple <= max_factor:
                    freq[d] += freq[multiple]
                    multiple += d

        bonus_by_cost = defaultdict(int)
        for factor, cost in items:
            bonus_pairs = freq[factor] - 1
            if bonus_pairs > 0 and cost <= 2 * cheapest:
                bonus_by_cost[cost] += bonus_pairs

        total = 0
        for cost in sorted(bonus_by_cost):
            available = bonus_by_cost[cost]
            take = min(available, budget // cost)
            total += 2 * take
            budget -= take * cost

        total += budget // cheapest
        return total