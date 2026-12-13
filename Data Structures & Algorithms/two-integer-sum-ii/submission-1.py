class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        length = len(numbers)
        r =  len(numbers) - 1
        l = 0
        while l < r:
            sum = numbers[l] + numbers[r]
            if sum == target:
                return [l+1,r+1]
            elif sum < target:
                l += 1
            elif sum > target:
                r -= 1
        