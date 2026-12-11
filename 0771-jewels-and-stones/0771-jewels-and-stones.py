class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        a=set()
        count =0
        for i in jewels:
            a.add(i)
        for j in stones:
            if j in a:
                count+=1
        return count