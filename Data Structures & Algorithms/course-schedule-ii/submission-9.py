class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        pre={i:[] for i in range(numCourses)}
        for i,j in prerequisites:
            pre[i].append(j)
        seen=set()
        complete=set()
        ans=[]
        def dfs(i):
            if i in seen:
                return False
            if i in complete:
                return True
            seen.add(i)
            for j in pre[i]:
                if not dfs(j):
                    return False
            seen.remove(i)
            complete.add(i)
            ans.append(i)
            return True
        for i in pre:
            if not dfs(i):
                return []
        return ans
            