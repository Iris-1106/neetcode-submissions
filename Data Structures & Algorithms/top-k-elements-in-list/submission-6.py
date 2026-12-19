class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        ans=[]
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                d[i]=d[i]+1
        m=sorted(d,key=d.get,reverse=True)
        for i in m[:k]:
            ans.append(i)
        return ans