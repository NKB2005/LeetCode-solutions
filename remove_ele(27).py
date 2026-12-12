class Solution(object):
    def removeElement(self, nums, val):
        result = []
        for i in nums:
            if val != i:
                result.append(i)
        nums[:] = result 
        return len(result)