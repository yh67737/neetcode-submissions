class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        pre={i:[] for i in range(numCourses)}
        for i,j in prerequisites:
            pre[i].append(j)
        seen=set()
        def dfs(i):
            if i in seen:
                return False
            seen.add(i)
            for j in pre[i]:
                if not dfs(j):
                    return False
            seen.remove(i)
            pre[i]=[]
            return True
        for i in pre:
            if not dfs(i):
                return False
        return True

        