class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int: 
        cars = sorted(zip(position, speed), reverse = True)
        fleets = 0
        last_arrival = 0
        for car in cars:
            arrival = (target-car[0])/car[1]
            if arrival > last_arrival:
                last_arrival = arrival
                fleets += 1
        return fleets