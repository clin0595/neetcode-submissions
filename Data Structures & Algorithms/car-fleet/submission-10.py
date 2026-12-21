class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        posSpdDict = {}
        toReturnDict = {}
        for j in range(len(position)):
            posSpdDict[position[j]] = speed[j]
        
        posSpdDict = dict(sorted(posSpdDict.items(), reverse=True))

        position = list(posSpdDict.keys())
        origPositionList = list(posSpdDict.keys())
        speed = list(posSpdDict.values())

        # ai wrote the rest, i misunderstood the problem...
        fleetTimes = []
        for i in range(len(position)):
            time = (target - position[i]) / speed[i]
            fleetTimes.append(time)
            # If this car arrives at or before the fleet ahead of it, it merges
            if len(fleetTimes) >= 2 and fleetTimes[-1] <= fleetTimes[-2]:
                fleetTimes.pop()

        return len(fleetTimes)
            

            

        
