class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [0] * len(nums)
        prevProducts = [1]
        postProducts = [1]
        for i in range(1, len(nums)):
            prevProducts.append(nums[i-1] * prevProducts[len(prevProducts)-1])
        for i in range(len(nums)-2, -1, -1):
            postProducts.append(nums[i+1] * postProducts[len(postProducts)-1])
        postProducts.reverse()
        for i in range(len(nums)):
            result[i] = prevProducts[i] * postProducts[i]
        return result