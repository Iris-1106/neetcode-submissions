class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        k=[]
        for i in range(len(arr)):
            j=i+1
            m=-1
            while j<len(arr):
                c=arr[j]
                m=max(c,m)
                j=j+1
            k.append(m)
        return k

        