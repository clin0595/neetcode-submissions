class TimeMap:

    def __init__(self):
        # dict with dict? or list?
        self.timeMap = {}
        self.timeMap

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.timeMap:
            self.timeMap[key] = []
        self.timeMap[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        # print(timestamp)

        if self.timeMap.get(key) != None:
            nestedLists = self.timeMap[key]
        else:
            return ""

        start = 0
        end = len(self.timeMap[key]) - 1
        toReturn = ""

        while start <= end:
            middle = (start + end) // 2
            # print("middle: " + str(middle))
            if nestedLists[middle][0] == timestamp or (nestedLists[middle][0] < timestamp and middle == (len(nestedLists) - 1)):
                # print("huh==")
                return nestedLists[middle][1]
            elif nestedLists[middle][0] < timestamp:
                toReturn = nestedLists[middle][1]
                # print("toReturn: " + str(toReturn))
                start = middle + 1
            elif nestedLists[middle][0] > timestamp:
                # print("huh")
                end = middle - 1
            # print("start: " + str(start))
            # print("end: " + str(end))
        return toReturn