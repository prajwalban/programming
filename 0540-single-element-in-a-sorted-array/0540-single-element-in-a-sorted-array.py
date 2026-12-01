class Solution:
    def singleNonDuplicate(self, a: List[int]) -> int:
        i=0
        j=len(a)-1
        while i<j:
            mid=i+(j-i)//2
            if mid%2==0:
                if a[mid] == a[mid+1]:
                    i=mid+2
                else:
                    j=mid
            else:
                if a[mid]==a[mid-1]:
                    i=mid+1
                else:
                    j=mid
        return a[i]
        