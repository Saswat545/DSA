class Solution:
    def bestTeamScore(self, scores: List[int], ages: List[int]) -> int:
        f = cache(lambda i,q=[v for _,v in sorted(zip(ages,scores))]:
            i<len(q) and q[i]+max(
                (f(j) for j in range(i+1,len(q)) if q[i]<=q[j]),default=0))
        
        return max(map(f,range(len(scores))))