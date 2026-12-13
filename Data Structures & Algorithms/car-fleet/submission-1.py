class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int: 
        cars = sorted(zip(position, speed), reverse = True)
        stack = []
        for car in cars:
            arrival = float((target-car[0])/car[1])
            if not stack or arrival > stack[-1]:
                stack.append(arrival)
        return len(stack)