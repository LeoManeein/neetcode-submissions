class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for num in nums:
            counts[num] += 1
        arr = []
        for num, cnt in counts.items():
            arr.append([cnt, num])
        arr.sort(reverse=True)
        return [item[1] for item in arr[:k]]