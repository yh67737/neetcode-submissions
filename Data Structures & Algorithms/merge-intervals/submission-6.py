class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        ans=[]
        ans.append(intervals[0])
        for i in range(1,len(intervals)):
            s,e=intervals[i]
            while s<=ans[0][1]:
                ans[0][1]=max(ans[0][1],e)
            while s>ans[0][1]:
                ans.append(intervals[i])
        return ans
