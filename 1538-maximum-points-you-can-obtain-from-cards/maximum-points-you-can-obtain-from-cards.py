class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        cur = best = sum(cardPoints[:k])
        for i in range(1, k + 1):
            cur += cardPoints[-i] - cardPoints[k - i]
            best = max(best, cur)
        return best