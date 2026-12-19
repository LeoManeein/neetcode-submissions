class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod, zerocnt = 1, 0

        res = [0] * len(nums)
        for i in nums:
            if i != 0:
                prod *= i
            else:
                zerocnt += 1
        for i, num in enumerate(nums):
            if num != 0 and zerocnt == 0:
                res[i] = prod // num
            elif num == 0 and zerocnt == 1:
                res[i] = prod
            else:
                res[i] = 0
        return res