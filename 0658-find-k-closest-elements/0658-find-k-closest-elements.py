class Solution:
    def findClosestElements(self, a: List[int], k: int, x: int) -> List[int]:
        i=0
        j=len(a)-k
        while(i<j):
            mid=i+(j-i)//2
            if x-a[mid]>a[mid+k]-x:
                i=mid+1
            else:
                j=mid
        return a[i:i+k]
        