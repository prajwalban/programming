class Solution:
    def twoSum(self, a: list[int], target: int) -> list[int]:
        h={}
        for index,i in enumerate(a):
            diff= target-i
            if diff in h:
                return(h[diff],index)
            else:
                h[i]=index
        return []
        