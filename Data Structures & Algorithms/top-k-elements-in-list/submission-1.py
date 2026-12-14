class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for num in nums:
            counts[num] += 1
        pairs = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)
        return [pair[0] for pair in pairs[:k]]