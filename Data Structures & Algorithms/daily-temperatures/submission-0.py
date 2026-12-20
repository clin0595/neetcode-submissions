class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        toReturn = [0] * len(temperatures)
        lesserIndexList = []
        for i in range(len(temperatures)):
            if i == 0:
                lesserIndexList.append(i)
            else:
                if temperatures[lesserIndexList[-1]] < temperatures[i]:
                    for j in reversed(range(len(lesserIndexList))):
                        if temperatures[lesserIndexList[j]] < temperatures[i]:
                            pastInd = lesserIndexList.pop()
                            toReturn[pastInd] = i - pastInd
                        else :
                            break
                lesserIndexList.append(i)
        return toReturn



