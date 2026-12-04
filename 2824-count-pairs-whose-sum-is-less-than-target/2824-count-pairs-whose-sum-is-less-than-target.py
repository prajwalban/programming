class Solution:
    def countPairs(self, a: List[int], target: int) -> int:
        a.sort()
        i=0
        j=len(a)-1
        c=0
        while(i<j):
            sum=a[i]+a[j]
            if(sum<target):
                c+=j-i
                i=i+1
            else:
                j=j-1
        return c
        