class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        res = []
        n = len(heights)
        for i in range(n-1):
            if max(heights[i+1:]) < heights[i]:
                res.append(i)
        res.append(n-1)
        return res

