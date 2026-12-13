class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indexByComplement = {}
        for i, num in enumerate(nums):
            if num in indexByComplement:
                return [indexByComplement[num], i]
            indexByComplement[target - num] = i