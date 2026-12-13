class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []
        for i in range(len(temperatures) - 1, -1, -1):
            while stack and (temperatures[stack[-1]] <= temperatures[i]):
                # top of stack shoud contain warmest day that we've iterated over
                stack.pop()
            if stack:
                # top of stack shoudl always contain a warmer temp then
                # finding differences in index between top of stack and current index
                res[i] = stack[-1] - i
            stack.append(i)
        return res

