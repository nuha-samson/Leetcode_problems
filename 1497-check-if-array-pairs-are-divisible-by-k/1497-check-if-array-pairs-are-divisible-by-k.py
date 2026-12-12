from collections import Counter

class Solution:
    def canArrange(self, arr: list[int], k: int) -> bool:
        count = Counter(x % k for x in arr)

        if count[0] % 2 != 0:
            return False

        for r in range(1, k):
            if count[r] != count[k - r]:
                return False

        return True