class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        # 
        ordered = sorted(intervals, key = lambda interval:interval[0])
        
        for start, end in ordered:
            if not res or start>res[-1][1]:
                res.append([start,end])
            else :
                res[-1][1]=max(res[-1][1],end)


        return res