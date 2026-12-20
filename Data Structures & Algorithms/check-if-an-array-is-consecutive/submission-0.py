class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        seen = set()
        currMin = nums[0]
        currMax = nums[0]
        for n in nums:
            if n in seen:
                return False
            if n < currMin:
                currMin = n
            if n > currMax:
                currMax = n
            seen.add(n)
        
        return currMax == currMin + len(nums) - 1
            

            

