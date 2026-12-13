class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []
        # for i in range(len(temperatures) - 1, -1, -1):
        #     while stack and (temperatures[stack[-1]] <= temperatures[i]):
        #         stack.pop()
        #         # top of stack should always contain a warmer day than current day
        #     if stack:
        #         # finding differences in index between top of stack and current index
        #         res[i] = stack[-1] - i
        #     stack.append(i)
        # return res

        for i in range(len(temperatures)):
            while stack and temperatures[stack[-1]] < temperatures[i]:
                res[stack[-1]] = i - stack[-1]
                stack.pop()
            stack.append(i)
        return res

