class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0
        for start in seen:
            count = 0
            if start - 1 in seen:
                continue
            end = start
            while end + 1 in seen:
                end += 1
            longest = max(longest, end - start + 1)
        return longest

            
            
